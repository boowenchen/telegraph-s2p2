#!/usr/bin/env bash
set -euo pipefail

BASELINE_DIR="${TELEGRAPH_BASELINE_DIR:-$HOME/telegraph-wasm-baseline}"
DATA_SRC="${TELEGRAPH_TRACK2_DATA_DIR:-$(pwd)/track2/data}"
EVAL_SRC="${TELEGRAPH_TRACK2_EVAL_DIR:-$(pwd)/track2/eval_unseen}"
DIST_OUT="${TELEGRAPH_TRACK2_DIST_DIR:-$(pwd)/adapters}"
COMPARE_PY="${TELEGRAPH_COMPARE_PY:-$(pwd)/track2/compare.py}"

cd "$BASELINE_DIR"
[ -f .venv/bin/activate ] && . .venv/bin/activate
export PATH="$HOME/go125/go/bin:$PATH"
mkdir -p data dist runs "$DIST_OUT"

INTENTS=(
  CARRIER_SERVICEABILITY
  COMMERCE_PURCHASE_VERIFY
  CONTENT_VERIFICATION
  RETURN_POLICY_VERIFY
  SHIP_RATE_ETA
)

export FOUNDATION_MODEL_PATH="$(pwd)/foundation/foundation.json"
export FOUNDATION_MODEL_HASH="$(sha256sum foundation/foundation.json | awk '{print $1}')"
export FOUNDATION_ENGINE_WASM_PATH="$(pwd)/foundation/foundation_engine.wasm"
export FOUNDATION_ENGINE_WASM_HASH="$(sha256sum foundation/foundation_engine.wasm | awk '{print $1}')"

# Auto-detect official Telegraph foundation/training-base first (matches node & adapterexec weights!)
HF_FOUNDATION="${TELEGRAPH_HF_FOUNDATION:-}"
if [ -z "$HF_FOUNDATION" ] && [ -d "$BASELINE_DIR/foundation/training-base" ]; then
  HF_FOUNDATION="$BASELINE_DIR/foundation/training-base"
fi
if [ -z "$HF_FOUNDATION" ]; then
  HF_FOUNDATION="$(python -c '
import glob, os
cands = sorted(glob.glob(os.path.expanduser("~/.cache/huggingface/hub/models--*minicheck*/snapshots/*")))
print(cands[-1] if cands else "lytang/MiniCheck-DeBERTa-v3-Large")
')"
fi
echo "Using HF_FOUNDATION=$HF_FOUNDATION"

for intent in "${INTENTS[@]}"; do
  cp "$DATA_SRC/${intent}.jsonl" "data/${intent}.jsonl"
done

echo "=== STEP 1: --check-data GATE FOR ALL 5 WAVE-4 NO-CHAMPION TARGETS ==="
for intent in "${INTENTS[@]}"; do
  echo "--- CHECK-DATA: $intent ---"
  python -m float_runtime.train_adapter --intent "$intent" --data "data/${intent}.jsonl" --check-data
done

verify_bit_exact() {
  local intent="$1"
  local pkg="$2"
  local port=18219
  ./adapterexec -listen "127.0.0.1:${port}" -package "$pkg" >/tmp/ae_${intent}.log 2>&1 &
  local pid=$!
  local ready=0
  for i in $(seq 1 180); do
    if ! kill -0 "$pid" 2>/dev/null; then
      echo "adapterexec exited early for $intent:"
      cat "/tmp/ae_${intent}.log"
      return 1
    fi
    if grep -q "listening" "/tmp/ae_${intent}.log" 2>/dev/null || (echo >/dev/tcp/127.0.0.1/${port}) 2>/dev/null; then
      ready=1
      break
    fi
    sleep 1
  done
  if [ "$ready" -ne 1 ]; then
    echo "adapterexec did not listen within 180s for $intent"
    kill "$pid" 2>/dev/null || true
    return 1
  fi
  local payload='{"batch":[{"tokens":[1,100,200,2]},{"tokens":[1,300,400,500,2]}]}'
  local r1 r2
  r1=$(curl -fsS -X POST "http://127.0.0.1:${port}/runnable" -H "Content-Type: application/json" -d "$payload")
  r2=$(curl -fsS -X POST "http://127.0.0.1:${port}/runnable" -H "Content-Type: application/json" -d "$payload")
  kill "$pid" 2>/dev/null || true
  wait "$pid" 2>/dev/null || true
  if [ "$r1" != "$r2" ] || [ -z "$r1" ]; then
    echo "BIT-EXACT MISMATCH for $intent!"
    return 1
  fi
  echo "BIT-EXACT VERIFIED ($intent): $r1"
  printf '%s\n' "$r1" > "dist/${intent}.verify.json"
}

echo "=== STEP 2: TRAIN (rank=4, alpha=8, lr=2e-5, epochs=1), EXPORT, BIT-EXACT & STRICT compare.py GATE ==="
for intent in "${INTENTS[@]}"; do
  echo "============================================================"
  echo "[$(date -u +%H:%M:%SZ)] WAVE-4 TARGET: $intent"
  echo "============================================================"
  if [ ! -f "dist/${intent}.safetensors" ]; then
    python -m float_runtime.train_adapter \
      --intent "$intent" \
      --data "data/${intent}.jsonl" \
      --out "runs/${intent}" \
      --epochs 1 \
      --lr 2e-5 \
      --lora-rank 4 \
      --lora-alpha 8 \
      --max-length 512 \
      --batch-size 1 \
      --grad-accum 16 \
      --eval-batch 4

    PEFT_DIR="runs/${intent}"
    if [ -d "runs/${intent}/adapter" ]; then
      PEFT_DIR="runs/${intent}/adapter"
    fi
    python tools/minicheck/export_adapter.py \
      --peft "$PEFT_DIR" \
      --manifest foundation/foundation.json \
      --class judgment \
      --intent "$intent" \
      --max-tokens 512 \
      --out "dist/${intent}.safetensors"
  fi

  if [ ! -f "dist/${intent}.verify.json" ]; then
    verify_bit_exact "$intent" "dist/${intent}.safetensors"
  fi

  echo "--- STRICT A/B BENCHMARK GATE (compare.py, min-delta=0.05) ---"
  set +e
  python "$COMPARE_PY" \
    --foundation "$HF_FOUNDATION" \
    --adapter "dist/${intent}.safetensors" \
    --eval-jsonl "$EVAL_SRC/${intent}.eval.jsonl" \
    --max-samples 120 \
    --min-delta 0.05 | tee "dist/${intent}.compare.json"
  rc=${PIPESTATUS[0]}
  set -e
  echo "compare.py exit code for ${intent}: ${rc}"
  if [ "$rc" -eq 0 ]; then
    cp "dist/${intent}.safetensors" "$DIST_OUT/"
    cp "dist/${intent}.verify.json" "$DIST_OUT/"
    cp "dist/${intent}.compare.json" "$DIST_OUT/"
    echo "[GATE PASS] ${intent} promoted to $DIST_OUT"
  else
    cp "dist/${intent}.compare.json" "$DIST_OUT/"
    echo "[GATE HOLD] ${intent} did not meet +5% gate (kept out of registration)"
  fi
done

echo "=== WAVE-4 PIPELINE COMPLETE ==="
ls -lh "$DIST_OUT"
