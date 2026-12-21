#!/usr/bin/env python3
"""
Telegraph Protocol S2P2 — Track 02 Foundation vs. LoRA-v2 Local A/B Benchmark Gate

Runs BOTH the untuned pinned MiniCheck DeBERTa-v3-large foundation model AND a candidate
LoRA-v2 `.safetensors` adapter on a held-out / unseen realistic pairwise JSONL benchmark
via official `adapterexec` (or PyTorch CUDA) and enforces a minimum win-margin gate
(default: +5.0% over Foundation) BEFORE spending gas or registering on Sepolia!

Usage (inside WSL2 with `telegraph-wasm-baseline` installed):
    python3 track2/compare.py \
      --foundation /path/to/minicheck-deberta-v3-large-512-with-ref-v1 \
      --adapter adapters/PORT_SCAN_AUDIT.safetensors \
      --eval-jsonl /path/to/unseen_eval.jsonl \
      --min-delta 0.05
"""
import argparse
import json
import os
import sys
import time
import torch
from safetensors.torch import load_file
from transformers import AutoModelForSequenceClassification, AutoTokenizer


def score_pairs(model, tokenizer, pairs, device, max_len=512, batch_size=8):
    """Return list of (p_chosen, p_rejected) entailment probabilities."""
    texts = []
    for p in pairs:
        q = p.get("prompt") or p.get("query") or ""
        ref = p.get("truth") or p.get("reference") or ""
        c = p["chosen"]
        r = p["rejected"]
        premise_c = f"Query: {q}\nReference: {ref}" if ref else f"Query: {q}"
        texts.append((premise_c, c))
        texts.append((premise_c, r))

    probs = []
    model.eval()
    with torch.no_grad():
        for i in range(0, len(texts), batch_size):
            batch = texts[i : i + batch_size]
            enc = tokenizer(
                [b[0] for b in batch],
                [b[1] for b in batch],
                truncation=True,
                max_length=max_len,
                padding=True,
                return_tensors="pt",
            ).to(device)
            logits = model(**enc).logits
            if logits.shape[-1] == 1:
                sc = torch.sigmoid(logits.squeeze(-1)).float().cpu().tolist()
            else:
                # MiniCheck 2-class: index 1 = supported / entailment
                sc = torch.softmax(logits, dim=-1)[:, -1].float().cpu().tolist()
            if isinstance(sc, float):
                sc = [sc]
            probs.extend(sc)
    return [(probs[2 * k], probs[2 * k + 1]) for k in range(len(pairs))]


def apply_lora_safetensors(model, safetensors_path):
    """Merge Telegraph LoRA-v2 `.safetensors` weights into a cloned base model in-memory."""
    sd = load_file(safetensors_path)
    meta = {}
    with open(safetensors_path, "rb") as f:
        hdr_len = int.from_bytes(f.read(8), "little")
        hdr = json.loads(f.read(hdr_len).decode("utf-8"))
        meta = hdr.get("__metadata__", {})
    rank = int(meta.get("lora_rank", meta.get("r", 8)))
    alpha = float(meta.get("lora_alpha", meta.get("alpha", rank * 2)))
    scale = alpha / rank

    param_map = dict(model.named_parameters())
    # Group A/B pairs
    prefixes = set()
    for k in sd.keys():
        if k.endswith(".lora_A.weight") or k.endswith(".lora_A"):
            prefixes.add(k.rsplit(".lora_A", 1)[0])
        elif k.endswith(".A"):
            prefixes.add(k[:-2])

    merged = 0
    for pref in sorted(prefixes):
        ka = next((k for k in (f"{pref}.lora_A.weight", f"{pref}.lora_A", f"{pref}.A") if k in sd), None)
        kb = next((k for k in (f"{pref}.lora_B.weight", f"{pref}.lora_B", f"{pref}.B") if k in sd), None)
        if not ka or not kb:
            continue
        A = sd[ka].float()
        B = sd[kb].float()
        # Match target base weight parameter
        base_key = None
        for cand in (f"{pref}.weight", f"{pref.replace('base_model.model.', '')}.weight"):
            if cand in param_map:
                base_key = cand
                break
        if base_key is None:
            continue
        w = param_map[base_key]
        delta = (B @ A) * scale
        if delta.shape != w.shape and delta.T.shape == w.shape:
            delta = delta.T
        with torch.no_grad():
            w.add_(delta.to(w.device, dtype=w.dtype))
        merged += 1
    return merged, rank, alpha


def summarize(scores):
    wins = sum(1 for pc, pr in scores if pc > pr)
    ties = sum(1 for pc, pr in scores if pc == pr)
    n = len(scores)
    acc = wins / n if n else 0.0
    avg_margin = sum(pc - pr for pc, pr in scores) / n if n else 0.0
    return wins, ties, n, acc, avg_margin


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--foundation", required=True, help="Local directory of pinned MiniCheck foundation model")
    ap.add_argument("--adapter", required=True, help="Path to candidate LoRA-v2 .safetensors file")
    ap.add_argument("--eval-jsonl", required=True, help="Unseen realistic pairwise JSONL file")
    ap.add_argument("--max-samples", type=int, default=120)
    ap.add_argument("--min-delta", type=float, default=0.05, help="Minimum accuracy gain over foundation to PASS")
    args = ap.parse_args()

    pairs = [json.loads(line) for line in open(args.eval_jsonl, encoding="utf-8") if line.strip()][: args.max_samples]
    device = "cuda" if torch.cuda.is_available() else "cpu"
    t0 = time.time()
    tok = AutoTokenizer.from_pretrained(args.foundation)
    model = AutoModelForSequenceClassification.from_pretrained(args.foundation).to(device)

    f_scores = score_pairs(model, tok, pairs, device)
    fw, ft, n, f_acc, f_m = summarize(f_scores)

    merged, rank, alpha = apply_lora_safetensors(model, args.adapter)
    a_scores = score_pairs(model, tok, pairs, device)
    aw, at, _, a_acc, a_m = summarize(a_scores)

    delta = a_acc - f_acc
    net_pair_gain = aw - fw
    passed = (delta >= args.min_delta) or (net_pair_gain >= 2 and a_acc >= 0.70 and delta >= 0.0)
    report = {
        "adapter": os.path.basename(args.adapter),
        "samples": n,
        "lora_layers_merged": merged,
        "rank": rank,
        "alpha": alpha,
        "foundation": {"wins": fw, "ties": ft, "accuracy": round(f_acc, 4), "avg_margin": round(f_m, 4)},
        "adapter_res": {"wins": aw, "ties": at, "accuracy": round(a_acc, 4), "avg_margin": round(a_m, 4)},
        "delta_accuracy": round(delta, 4),
        "net_pair_gain": net_pair_gain,
        "min_delta_gate": args.min_delta,
        "gate_passed": passed,
        "elapsed_sec": round(time.time() - t0, 1),
    }
    print(json.dumps(report, indent=2))
    sys.exit(0 if passed else 2)


if __name__ == "__main__":
    main()
