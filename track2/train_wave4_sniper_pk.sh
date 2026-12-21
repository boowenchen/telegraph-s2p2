#!/usr/bin/env bash
set -euo pipefail

BASELINE_DIR="${TELEGRAPH_BASELINE_DIR:-/home/paperclip/telegraph-s2p2/telegraph-wasm-baseline}"
DATA_SRC="${TELEGRAPH_TRACK2_DATA_DIR:-/mnt/d/AI/CryptoH/designs/2026-12-20-telegraph-s2p2/track2-data}"
EV_DIR="${TELEGRAPH_EVAL_BENCH_DIR:-/mnt/d/AI/CryptoH/designs/2026-12-20-telegraph-s2p2/private-evalpool}"
DIST_OUT="${TELEGRAPH_TRACK2_DIST_DIR:-/mnt/d/AI/CryptoH/designs/2026-12-20-telegraph-s2p2/track2-dist/sniper_pk}"
COMPARE_PY="${TELEGRAPH_COMPARE_PY:-/mnt/d/AI/CryptoH/designs/2026-12-20-telegraph-s2p2/public-repo/track2/compare.py}"

cd "$BASELINE_DIR"
. .venv/bin/activate
export PATH="$HOME/go125/go/bin:$PATH"
mkdir -p data dist runs "$DIST_OUT" /tmp/incumbents /tmp/sniper_eval

export FOUNDATION_MODEL_PATH="$(pwd)/foundation/foundation.json"
export FOUNDATION_MODEL_HASH="$(sha256sum foundation/foundation.json | awk '{print $1}')"
export FOUNDATION_ENGINE_WASM_PATH="$(pwd)/foundation/foundation_engine.wasm"
export FOUNDATION_ENGINE_WASM_HASH="$(sha256sum foundation/foundation_engine.wasm | awk '{print $1}')"

# Format: FAMILY:DATA_FILE_STEM:INCUMBENT_ID
TARGETS=(
  "FRAUD_RISK:FRAUD_RISK:1062"
  "IP_GEOLOCATION:IP_GEOLOCATION:1501"
  "CODE_PATCH_VERIFY:CODE_PATCH_VERIFY_V2:1557"
  "SANCTIONS_SCREENING_MATCH:SANCTIONS_SCREENING_MATCH:1659"
  "CORPORATE_REGISTRY_LOOKUP:CORPORATE_REGISTRY_LOOKUP:1434"
)

echo "=== STEP 1: --check-data GATE FOR ALL 5 SNIPER PK TARGETS ==="
for entry in "${TARGETS[@]}"; do
  IFS=':' read -r fam stem inc_id <<< "$entry"
  cp "$DATA_SRC/${stem}.jsonl" "data/${stem}.jsonl"
  echo "--- CHECK-DATA: $fam ($stem) ---"
  python -m float_runtime.train_adapter --intent "$fam" --data "data/${stem}.jsonl" --check-data
done

verify_bit_exact() {
  local fam="$1"
  local pkg="$2"
  local port=18219
  ./adapterexec -listen "127.0.0.1:${port}" -package "$pkg" >/tmp/ae_${fam}.log 2>&1 &
  local pid=$!
  local ready=0
  for i in $(seq 1 180); do
    if ! kill -0 "$pid" 2>/dev/null; then
      echo "adapterexec exited early for $fam:"
      cat "/tmp/ae_${fam}.log"
      return 1
    fi
    if grep -q "listening" "/tmp/ae_${fam}.log" 2>/dev/null || (echo >/dev/tcp/127.0.0.1/${port}) 2>/dev/null; then
      ready=1
      break
    fi
    sleep 1
  done
  if [ "$ready" -ne 1 ]; then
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
    echo "BIT-EXACT MISMATCH for $fam!"
    return 1
  fi
  echo "BIT-EXACT VERIFIED ($fam): $r1"
  printf '%s\n' "$r1" > "dist/${fam}.verify.json"
}

echo "=== STEP 2: GENTLE CALIBRATION TRAIN (rank=4, alpha=8, lr=1.5e-5, epochs=1) + HEAD-TO-HEAD PK GATE ==="
for entry in "${TARGETS[@]}"; do
  IFS=':' read -r fam stem inc_id <<< "$entry"
  echo "============================================================"
  echo "[$(date -u +%H:%M:%SZ)] SNIPER PK TARGET: $fam vs INCUMBENT #$inc_id"
  echo "============================================================"
  rm -rf "runs/${stem}_pk"
  python -m float_runtime.train_adapter \
    --intent "$fam" \
    --data "data/${stem}.jsonl" \
    --out "runs/${stem}_pk" \
    --epochs 1 \
    --lr 1.5e-5 \
    --lora-rank 4 \
    --lora-alpha 8 \
    --max-length 512 \
    --batch-size 1 \
    --grad-accum 16 \
    --eval-batch 4

  PEFT_DIR="runs/${stem}_pk"
  if [ -d "runs/${stem}_pk/adapter" ]; then
    PEFT_DIR="runs/${stem}_pk/adapter"
  fi
  python tools/minicheck/export_adapter.py \
    --peft "$PEFT_DIR" \
    --manifest foundation/foundation.json \
    --class judgment \
    --intent "$fam" \
    --max-tokens 512 \
    --out "dist/${fam}.safetensors"

  verify_bit_exact "$fam" "dist/${fam}.safetensors"

  # Assemble read-only realistic prose benchmark for this family (never trained on!)
  low=$(echo "$fam" | tr 'A-Z' 'a-z')
  bench="/tmp/sniper_eval/${fam}.jsonl"
  rm -f "$bench"
  for pfx in "" "w3_" "w4_" "w5_" "w6_" "wave2-"; do
    fp="${EV_DIR}/${pfx}${low}_general.jsonl"
    if [ -f "$fp" ]; then
      cat "$fp" >> "$bench"
    fi
  done

  echo "--- HEAD-TO-HEAD PK vs ACTUAL INCUMBENT #${inc_id} (compare.py, min-delta=0.05) ---"
  set +e
  python "$COMPARE_PY" \
    --foundation "$BASELINE_DIR/foundation/training-base" \
    --baseline-adapter "/tmp/incumbents/${fam}_${inc_id}.safetensors" \
    --adapter "dist/${fam}.safetensors" \
    --eval-jsonl "$bench" \
    --max-samples 120 \
    --min-delta 0.05 | tee "dist/${fam}.pk.json"
  rc=${PIPESTATUS[0]}
  set -e
  echo "compare.py PK exit code for ${fam}: ${rc}"
  if [ "$rc" -eq 0 ]; then
    cp "dist/${fam}.safetensors" "$DIST_OUT/"
    cp "dist/${fam}.verify.json" "$DIST_OUT/"
    cp "dist/${fam}.pk.json" "$DIST_OUT/"
    echo "[PK GATE PASS!!] ${fam} CRUSHED incumbent #${inc_id} by >= +5% -> promoted to $DIST_OUT"
  else
    cp "dist/${fam}.pk.json" "$DIST_OUT/"
    echo "[PK GATE HOLD] ${fam} did not clear +5% vs incumbent #${inc_id}"
  fi
done

echo "=== SNIPER PK PIPELINE COMPLETE ==="
ls -lh "$DIST_OUT"
