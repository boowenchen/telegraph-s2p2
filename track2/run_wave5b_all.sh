#!/usr/bin/env bash
set -euo pipefail

BASE="/home/paperclip/telegraph-s2p2/telegraph-wasm-baseline"
PY="$BASE/.venv/bin/python"
TRAIN="/mnt/d/AI/CryptoH/designs/2026-12-20-telegraph-s2p2/public-repo/track2/train_wave5_lora.py"
DATA_ROOT="/home/paperclip/telegraph-s2p2/wave5b_benchmarks"
GUARD="/home/paperclip/telegraph-s2p2/wave5_benchmarks/guard.jsonl"
OUT_DIST="$BASE/dist"
WIN_OUT="/mnt/d/AI/CryptoH/designs/2026-12-20-telegraph-s2p2/track2-dist/wave5"
mkdir -p "$OUT_DIST" "$WIN_OUT"

run_fam() {
  local fam="$1"
  local rank="$2"
  local alpha="$3"
  local targets="$4"
  local margin="$5"
  local epochs="$6"
  local seeds="$7"

  echo "============================================================"
  echo ">>> WAVE 5B TRAINING: $fam (r=$rank, a=$alpha, targets=$targets, m=$margin, ep=$epochs)"
  echo "============================================================"
  local out_sf="$WIN_OUT/${fam}.safetensors"
  local out_rep="$WIN_OUT/${fam}.wave5.json"

  "$PY" "$TRAIN" \
    --intent "$fam" \
    --data-dir "$DATA_ROOT/$fam" \
    --guard-file "$GUARD" \
    --out-file "$out_sf" \
    --report-file "$out_rep" \
    --rank "$rank" \
    --alpha "$alpha" \
    --targets "$targets" \
    --lr-a 5e-5 \
    --lora-plus-ratio 8.0 \
    --head-lr 2e-4 \
    --margin "$margin" \
    --lambda-kl 0.1 \
    --lp-epochs 1 \
    --epochs "$epochs" \
    --batch-size 4 \
    --grad-accum 4 \
    --seeds "$seeds"

  cp -f "$out_sf" "$OUT_DIST/wave5_${fam}.safetensors"
  echo ">>> DONE $fam -> $out_sf (copied to $OUT_DIST/wave5_${fam}.safetensors)"
}

# Priority order: 3 NO_CHAMP targets + 1 ultra-soft 0.5926 target
run_fam "TEXT_CLASSIFICATION" 8 16.0 "attn.query,attn.value" 0.0 3 "42,1024"
run_fam "URL_SCAN"            8 16.0 "attn.query,attn.value" 0.0 3 "42,1024"
run_fam "FRAUD_DETECTION"     8 16.0 "attn.query,attn.value" 0.0 3 "42,1024"
run_fam "CHAT_COMPLETION"     8 16.0 "attn.query,attn.value" 0.0 3 "42,1024"

echo "=== ALL 4 WAVE 5B ADAPTERS FINISHED ==="
