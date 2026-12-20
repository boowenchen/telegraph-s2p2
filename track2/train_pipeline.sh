#!/usr/bin/env bash
set -euo pipefail
cd ~/telegraph-s2p2/telegraph-wasm-baseline
. .venv/bin/activate
export PATH="$HOME/go125/go/bin:$PATH"
mkdir -p data dist runs /mnt/d/AI/CryptoH/designs/2026-12-20-telegraph-s2p2/track2-dist
cp /mnt/d/AI/CryptoH/designs/2026-12-20-telegraph-s2p2/track2-data/*.jsonl data/

INTENTS=(
  ROUTE_ETA
  MINING_HASHPRICE_VERIFY
  VULNERABILITY_TRIAGE
  INVOICE_LEDGER_RECONCILE
  CODE_PATCH_VERIFY
  SECURITY_REVIEW
)

for intent in "${INTENTS[@]}"; do
  echo "============================================================"
  echo "[$(date -u +%H:%M:%SZ)] TRAINING: $intent"
  echo "============================================================"
  if [ -f "dist/${intent}.safetensors" ]; then
    echo "Already exported dist/${intent}.safetensors, skipping train"
  else
    python -m float_runtime.train_adapter \
      --intent "$intent" \
      --data "data/${intent}.jsonl" \
      --out "runs/${intent}" \
      --epochs 3 \
      --lr 1e-4 \
      --lora-rank 8 \
      --lora-alpha 16 \
      --max-length 512 \
      --batch-size 1 \
      --grad-accum 16 \
      --eval-batch 4

    PEFT_DIR="runs/${intent}"
    if [ -d "runs/${intent}/adapter" ]; then
      PEFT_DIR="runs/${intent}/adapter"
    elif [ -d "runs/${intent}/peft" ]; then
      PEFT_DIR="runs/${intent}/peft"
    fi
    echo "Exporting from PEFT_DIR=$PEFT_DIR"
    python tools/minicheck/export_adapter.py \
      --peft "$PEFT_DIR" \
      --manifest foundation/foundation.json \
      --class judgment \
      --intent "$intent" \
      --max-tokens 512 \
      --out "dist/${intent}.safetensors"
  fi

  echo "[$(date -u +%H:%M:%SZ)] VERIFYING BIT-EXACT: $intent"
  ./adapterbuild lora \
    --package "dist/${intent}.safetensors" \
    --foundation foundation/foundation.json \
    --intent "$intent" \
    --class judgment \
    --engine foundation/foundation_engine.wasm \
    --foundation-onnx foundation/foundation.json \
    --score

  cp "dist/${intent}.safetensors" /mnt/d/AI/CryptoH/designs/2026-12-20-telegraph-s2p2/track2-dist/
  cp dist/${intent}*json /mnt/d/AI/CryptoH/designs/2026-12-20-telegraph-s2p2/track2-dist/ 2>/dev/null || true
  echo "[$(date -u +%H:%M:%SZ)] DONE: $intent"
done

echo "=== ALL 6 TRACK 02 ADAPTERS TRAINED, EXPORTED & BIT-EXACT VERIFIED ==="
ls -lh dist/
