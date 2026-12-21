#!/usr/bin/env bash
set -euo pipefail
cd ~/telegraph-s2p2/telegraph-wasm-baseline
. .venv/bin/activate
export PATH="$HOME/go125/go/bin:$PATH"
mkdir -p data dist runs /mnt/d/AI/CryptoH/designs/2026-12-20-telegraph-s2p2/track2-dist

INTENTS=(
  PORT_SCAN_AUDIT
  FARE_RULE_VERIFY
  WEATHER_FORECAST_VERIFY
  EVENT_OUTCOME_RESOLUTION
)

for intent in "${INTENTS[@]}"; do
  cp "/mnt/d/AI/CryptoH/designs/2026-12-20-telegraph-s2p2/track2-data/${intent}.jsonl" "data/${intent}.jsonl"
done

export FOUNDATION_MODEL_PATH="$(pwd)/foundation/foundation.json"
export FOUNDATION_MODEL_HASH="$(sha256sum foundation/foundation.json | awk '{print $1}')"
export FOUNDATION_ENGINE_WASM_PATH="$(pwd)/foundation/foundation_engine.wasm"
export FOUNDATION_ENGINE_WASM_HASH="$(sha256sum foundation/foundation_engine.wasm | awk '{print $1}')"

echo "=== STEP 1: --check-data GATE FOR ALL 4 WAVE-3 NO-CHAMPION TARGETS ==="
for intent in "${INTENTS[@]}"; do
  echo "--- CHECK-DATA: $intent ---"
  python -m float_runtime.train_adapter --intent "$intent" --data "data/${intent}.jsonl" --check-data
done

verify_bit_exact() {
  local intent="$1"
  local pkg="$2"
  local port=18199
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

echo "=== STEP 2: GENTLE CALIBRATION TRAIN (rank=4, alpha=8, lr=2e-5, epochs=1), EXPORT & BIT-EXACT VERIFY ==="
for intent in "${INTENTS[@]}"; do
  echo "============================================================"
  echo "[$(date -u +%H:%M:%SZ)] TARGET: $intent"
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

  cp "dist/${intent}.safetensors" /mnt/d/AI/CryptoH/designs/2026-12-20-telegraph-s2p2/track2-dist/
  cp "dist/${intent}.verify.json" /mnt/d/AI/CryptoH/designs/2026-12-20-telegraph-s2p2/track2-dist/
  echo "[$(date -u +%H:%M:%SZ)] DONE & COPIED: $intent"
done

echo "=== ALL 4 WAVE-3 GENTLE-CALIBRATION TRACK 02 ADAPTERS COMPLETE ==="
ls -lh dist/
