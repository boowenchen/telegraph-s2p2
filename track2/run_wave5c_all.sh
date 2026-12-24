#!/usr/bin/env bash
set -euo pipefail

BASE="/home/paperclip/telegraph-s2p2/telegraph-wasm-baseline"
PY="$BASE/.venv/bin/python"
TRAIN="/mnt/d/AI/CryptoH/designs/2026-12-20-telegraph-s2p2/public-repo/track2/train_wave5_lora.py"
DATA_ROOT="/home/paperclip/telegraph-s2p2/wave5c_benchmarks"
GUARD="/home/paperclip/telegraph-s2p2/wave5_benchmarks/guard.jsonl"
OUT_DIST="$BASE/dist"
WIN_OUT="/mnt/d/AI/CryptoH/designs/2026-12-20-telegraph-s2p2/track2-dist/wave5c"
mkdir -p "$OUT_DIST" "$WIN_OUT"

run_fam() {
  local fam="$1"
  local tag="$2"
  echo "============================================================"
  echo ">>> WAVE 5C TRAINING (fixed PEFT init): $fam -> $tag"
  echo "============================================================"
  local out_sf="$WIN_OUT/${tag}.safetensors"
  local out_rep="$WIN_OUT/${tag}.wave5.json"

  "$PY" "$TRAIN" \
    --intent "$fam" \
    --data-dir "$DATA_ROOT/$fam" \
    --guard-file "$GUARD" \
    --out-file "$out_sf" \
    --report-file "$out_rep" \
    --rank 8 \
    --alpha 16.0 \
    --targets "attn.query,attn.value" \
    --lr-a 5e-5 \
    --lora-plus-ratio 8.0 \
    --head-lr 2e-4 \
    --margin 0.0 \
    --lambda-kl 0.1 \
    --lp-epochs 1 \
    --epochs 3 \
    --batch-size 4 \
    --grad-accum 4 \
    --seeds "42,1024"

  cp -f "$out_sf" "$OUT_DIST/${tag}.safetensors"
  echo ">>> DONE $fam -> $OUT_DIST/${tag}.safetensors"
}

run_fam "SEMANTIC_SIMILARITY"     "wave5c_SEMANTIC_SIMILARITY"
run_fam "ENTITY_EXTRACTION"       "wave5c_ENTITY_EXTRACTION"
run_fam "TEXT_AUTHENTICITY_CHECK" "wave5c_TEXT_AUTHENTICITY_CHECK"
run_fam "GRAMMAR_SPELL_CHECK"     "wave5c_GRAMMAR_SPELL_CHECK"

echo "=== ALL 4 WAVE 5C PUBLIC-BENCHMARK ADAPTERS FINISHED ==="
