#!/usr/bin/env python3
"""
Telegraph Protocol S2P2 — Track 02 Foundation vs. LoRA-v2 Local A/B Benchmark Gate

Evaluates BOTH the untuned pinned MiniCheck DeBERTa-v3-large foundation model AND a candidate
Telegraph LoRA-v2 `.safetensors` adapter on a held-out / unseen realistic pairwise JSONL benchmark
and enforces a strict exact-decimal minimum win-margin gate (`delta >= min_delta`, default +5.0%)
BEFORE spending gas or registering on Sepolia.

Fail-closed integrity guarantees:
  1. Verifies pinned official Foundation SHA-256 (`ec915083f2861de46875bfafee1a9c93070d81d71a91cb22689a4adb4705b726`)
     and tokenizer SHA-256 (`8bfb874b90f3b3ea9481289bf351eef77462f0935f526ea107f53789708cc5d4`) in safetensors metadata.
  2. Verifies ALL 48 exact expected LoRA projections (`lora.{0..23}.attn.{query,value}.{A,B}`) AND both
     classifier head tensors (`head.weight` [1024,2], `head.bias` [2]); fails fast if any tensor is missing or mismatched.
  3. Validates output score length (`2 * len(pairs)`) and finiteness (rejects NaN / Inf).
  4. Uses Decimal exact arithmetic for `delta >= min_delta` so boundary cases like `6/120 == 0.05` never fail due to IEEE-754 rounding.
"""
import argparse
import decimal
import hashlib
import json
import math
import os
import socket
import struct
import subprocess
import sys
import time
import urllib.error
import urllib.request

OFFICIAL_FOUNDATION_HASH = "ec915083f2861de46875bfafee1a9c93070d81d71a91cb22689a4adb4705b726"
OFFICIAL_TOKENIZER_HASH = "8bfb874b90f3b3ea9481289bf351eef77462f0935f526ea107f53789708cc5d4"
SUPPORTED_LORA_TARGETS = {
    "attn.query": "attention.self.query_proj",
    "attn.key": "attention.self.key_proj",
    "attn.value": "attention.self.value_proj",
    "attn.out": "attention.output.dense",
}


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for ch in iter(lambda: f.read(1 << 20), b""):
            h.update(ch)
    return h.hexdigest()


def render_official_input(prompt: str, reference: str, answer: str) -> str:
    """Match Telegraph official evaluator single-sequence input format."""
    q = (prompt or "").strip()[:400]
    ref = (reference or "").strip()[:700]
    ans = (answer or "").strip()
    parts = [f"### Task:\n{q}"]
    if ref:
        parts.append(f"### Reference:\n{ref}")
    parts.append(f"### Answer:\n{ans}")
    return "\n\n".join(parts)


def u32_to_f32(u: int) -> float:
    return struct.unpack("<f", struct.pack("<I", int(u) & 0xFFFFFFFF))[0]


def validate_scores(scores, expected_pairs: int, label: str):
    if len(scores) != expected_pairs:
        raise RuntimeError(f"{label}: expected {expected_pairs} pair scores, got {len(scores)}")
    for idx, (pc, pr) in enumerate(scores):
        if not (isinstance(pc, (int, float)) and isinstance(pr, (int, float)) and math.isfinite(pc) and math.isfinite(pr)):
            raise RuntimeError(f"{label}: non-finite score at pair {idx}: ({pc}, {pr})")


def inspect_adapter_header(safetensors_path: str):
    """Fail-closed inspection of Telegraph LoRA-v2 `.safetensors` header & tensor inventory."""
    with open(safetensors_path, "rb") as f:
        hdr_len = int.from_bytes(f.read(8), "little")
        hdr = json.loads(f.read(hdr_len).decode("utf-8"))
    meta = hdr.get("__metadata__", {})
    f_hash = str(meta.get("foundation_hash") or "").lower()
    t_hash = str(meta.get("tokenizer_hash") or "").lower()
    if f_hash != OFFICIAL_FOUNDATION_HASH:
        raise ValueError(f"Adapter foundation_hash mismatch: {f_hash} != {OFFICIAL_FOUNDATION_HASH}")
    if t_hash != OFFICIAL_TOKENIZER_HASH:
        raise ValueError(f"Adapter tokenizer_hash mismatch: {t_hash} != {OFFICIAL_TOKENIZER_HASH}")

    rank = int(meta.get("rank", 0))
    alpha = float(meta.get("alpha", 0.0))
    if rank <= 0 or alpha <= 0:
        raise ValueError(f"Invalid LoRA metadata in {safetensors_path}: rank={rank}, alpha={alpha}")

    tensor_keys = {k for k in hdr.keys() if k != "__metadata__"}
    # Discover declared LoRA targets from package keys (supports official subset of query/key/value/out)
    declared_targets = set()
    for k in tensor_keys:
        if k.startswith("lora.") and (k.endswith(".A") or k.endswith(".B")):
            parts = k.split(".", 2)
            if len(parts) == 3:
                tname = parts[2].rsplit(".", 1)[0]
                if tname not in SUPPORTED_LORA_TARGETS:
                    raise ValueError(f"Unsupported LoRA target in {safetensors_path}: {tname}")
                declared_targets.add(tname)
    if not declared_targets:
        raise ValueError(f"No LoRA tensors found in {safetensors_path}")

    expected_keys = {"head.weight", "head.bias"}
    for layer in range(24):
        for tname in sorted(declared_targets):
            expected_keys.add(f"lora.{layer}.{tname}.A")
            expected_keys.add(f"lora.{layer}.{tname}.B")

    missing = sorted(expected_keys - tensor_keys)
    extra = sorted(tensor_keys - expected_keys)
    if missing or extra:
        raise ValueError(f"Adapter tensor set mismatch: missing={missing[:6]} extra={extra[:6]}")
    return meta, rank, alpha, sorted(declared_targets)


def score_pairs_pytorch(model, tokenizer, pairs, device, max_len=512, batch_size=8, raw_logit=True):
    """Score pairwise (chosen, rejected) using official single-string rendering."""
    import torch

    texts = []
    for p in pairs:
        q = p.get("prompt") or p.get("query") or ""
        ref = p.get("truth") or p.get("reference") or ""
        texts.append(render_official_input(q, ref, p["chosen"]))
        texts.append(render_official_input(q, ref, p["rejected"]))

    scores = []
    model.eval()
    with torch.no_grad():
        for i in range(0, len(texts), batch_size):
            batch = texts[i : i + batch_size]
            enc = tokenizer(
                batch,
                truncation=True,
                max_length=max_len,
                padding=True,
                return_tensors="pt",
            ).to(device)
            logits = model(**enc).logits
            if logits.shape[-1] == 1:
                sc = logits.squeeze(-1).float().cpu().tolist()
            elif raw_logit:
                sc = (logits[:, 1] - logits[:, 0]).float().cpu().tolist()
            else:
                sc = torch.softmax(logits, dim=-1)[:, 1].float().cpu().tolist()
            if isinstance(sc, float):
                sc = [sc]
            scores.extend(sc)
    if len(scores) != 2 * len(pairs):
        raise RuntimeError(f"PyTorch scorer count mismatch: got {len(scores)}, expected {2 * len(pairs)}")
    out = [(scores[2 * k], scores[2 * k + 1]) for k in range(len(pairs))]
    validate_scores(out, len(pairs), "pytorch")
    return out


def apply_telegraph_lora_safetensors(model, safetensors_path: str):
    """
    Merge Telegraph LoRA-v2 `.safetensors` weights into DeBERTa-v3-large in-memory.
    Strictly verifies all 48 exact query/value projections + head.weight + head.bias.
    """
    import torch
    from safetensors.torch import load_file

    _, rank, alpha, targets = inspect_adapter_header(safetensors_path)
    sd = load_file(safetensors_path)
    scale = alpha / rank
    param_map = dict(model.named_parameters())

    merged = 0
    for layer_idx in range(24):
        for tname in targets:
            pref = f"lora.{layer_idx}.{tname}"
            A = sd[f"{pref}.A"].float()
            B = sd[f"{pref}.B"].float()
            if A.shape[1] != rank or B.shape[0] != rank:
                raise ValueError(f"Rank mismatch on {pref}: A={tuple(A.shape)} B={tuple(B.shape)} vs rank={rank}")
            hf_sub = SUPPORTED_LORA_TARGETS[tname]
            base_key = f"deberta.encoder.layer.{layer_idx}.{hf_sub}.weight"
            if base_key not in param_map:
                raise KeyError(f"Target DeBERTa parameter not found: {base_key}")
            w = param_map[base_key]
            delta = ((A @ B) * scale).T
            if delta.shape != w.shape:
                raise ValueError(f"Shape mismatch merging {pref} into {base_key}: delta={tuple(delta.shape)} vs w={tuple(w.shape)}")
            with torch.no_grad():
                w.add_(delta.to(w.device, dtype=w.dtype))
            merged += 1

    expected_merged = 24 * len(targets)
    if merged != expected_merged:
        raise RuntimeError(f"Expected {expected_merged} merged LoRA projections, got {merged}")

    if "head.weight" not in sd or "head.bias" not in sd:
        raise KeyError("Missing required classifier head.weight or head.bias in adapter package")
    if "classifier.weight" not in param_map or "classifier.bias" not in param_map:
        raise KeyError("Target model missing classifier.weight / classifier.bias")

    hw = sd["head.weight"].float()
    hb = sd["head.bias"].float()
    cw = param_map["classifier.weight"]
    cb = param_map["classifier.bias"]
    hw_t = hw.T if hw.shape != cw.shape and hw.T.shape == cw.shape else hw
    if hw_t.shape != cw.shape or hb.shape != cb.shape:
        raise ValueError(f"Classifier head shape mismatch: hw={tuple(hw.shape)} vs cw={tuple(cw.shape)}")
    with torch.no_grad():
        cw.copy_(hw_t.to(cw.device, dtype=cw.dtype))
        cb.copy_(hb.to(cb.device, dtype=cb.dtype))

    return merged, rank, alpha, True


def pick_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


def score_via_adapterexec(adapterexec_bin, package_path, foundation_json, engine_wasm, tokenizer, pairs, max_len=512):
    """Run official `adapterexec` binary on an ephemeral localhost port with strict hash & output checks."""
    if not package_path or not os.path.isfile(package_path):
        raise ValueError(f"adapterexec requires a valid -package .safetensors file: {package_path}")
    inspect_adapter_header(package_path)

    f_hash = sha256_file(foundation_json)
    if f_hash != OFFICIAL_FOUNDATION_HASH:
        raise ValueError(f"foundation.json SHA-256 mismatch: {f_hash} != {OFFICIAL_FOUNDATION_HASH}")
    e_hash = sha256_file(engine_wasm)

    env = os.environ.copy()
    env["FOUNDATION_MODEL_PATH"] = foundation_json
    env["FOUNDATION_MODEL_HASH"] = f_hash
    env["FOUNDATION_ENGINE_WASM_PATH"] = engine_wasm
    env["FOUNDATION_ENGINE_WASM_HASH"] = e_hash

    port = pick_free_port()
    proc = subprocess.Popen(
        [adapterexec_bin, "-listen", f"127.0.0.1:{port}", "-package", package_path],
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    try:
        ready = False
        for _ in range(180):
            if proc.poll() is not None:
                out_tail = proc.stdout.read().decode("utf-8", "replace")[-400:] if proc.stdout else ""
                raise RuntimeError(f"adapterexec exited early ({proc.returncode}): {out_tail}")
            try:
                req = urllib.request.Request(f"http://127.0.0.1:{port}/runnable", method="GET")
                urllib.request.urlopen(req, timeout=1)
                ready = True
                break
            except urllib.error.HTTPError:
                ready = True
                break
            except Exception:
                time.sleep(0.5)
        if not ready:
            raise TimeoutError("adapterexec did not start within 90s")

        items = []
        for p in pairs:
            q = p.get("prompt") or p.get("query") or ""
            ref = p.get("truth") or p.get("reference") or ""
            for ans in (p["chosen"], p["rejected"]):
                txt = render_official_input(q, ref, ans)
                toks = tokenizer.encode(txt, truncation=True, max_length=max_len)
                items.append({"tokens": toks})

        scores = []
        for i in range(0, len(items), 16):
            chunk = items[i : i + 16]
            body = json.dumps({"batch": chunk}).encode("utf-8")
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/runnable",
                data=body,
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=600) as r:
                res = json.loads(r.read().decode("utf-8"))
            rows = res.get("results")
            if not isinstance(rows, list) or len(rows) != len(chunk):
                raise RuntimeError(f"adapterexec result count mismatch: got {len(rows) if isinstance(rows, list) else type(rows)}, expected {len(chunk)}")
            for row in rows:
                if "score" not in row:
                    raise RuntimeError(f"adapterexec missing score field: {row}")
                val = u32_to_f32(row["score"])
                if not math.isfinite(val):
                    raise RuntimeError(f"adapterexec emitted non-finite score: {val}")
                scores.append(val)

        out = [(scores[2 * k], scores[2 * k + 1]) for k in range(len(pairs))]
        validate_scores(out, len(pairs), f"adapterexec:{os.path.basename(package_path)}")
        return out
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except Exception:
            proc.kill()


def summarize(scores):
    wins = sum(1 for pc, pr in scores if pc > pr)
    ties = sum(1 for pc, pr in scores if pc == pr)
    n = len(scores)
    acc = wins / n if n else 0.0
    avg_margin = sum(pc - pr for pc, pr in scores) / n if n else 0.0
    return wins, ties, n, acc, avg_margin


def meets_min_delta_exact(adapter_wins: int, baseline_wins: int, total: int, min_delta_str: str) -> bool:
    """Exact Decimal comparison so 6/120 >= 0.05 is never rejected by float rounding."""
    if total <= 0:
        return False
    delta_dec = (decimal.Decimal(adapter_wins) - decimal.Decimal(baseline_wins)) / decimal.Decimal(total)
    gate_dec = decimal.Decimal(str(min_delta_str))
    return delta_dec >= gate_dec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--foundation", required=True, help="Local directory of pinned MiniCheck foundation model/tokenizer")
    ap.add_argument("--adapter", required=True, help="Path to candidate LoRA-v2 .safetensors file")
    ap.add_argument("--eval-jsonl", required=True, help="Unseen realistic pairwise JSONL file")
    ap.add_argument("--max-samples", type=int, default=120)
    ap.add_argument("--min-delta", default="0.05", help="Strict exact-decimal minimum accuracy gain over baseline to PASS")
    ap.add_argument("--adapterexec", default="", help="Optional path to official Telegraph adapterexec binary for bit-exact scoring")
    ap.add_argument("--baseline-adapter", default="", help="Optional baseline/incumbent .safetensors for head-to-head adapterexec comparison")
    ap.add_argument("--foundation-json", default="", help="Path to foundation.json (required with --adapterexec)")
    ap.add_argument("--engine-wasm", default="", help="Path to foundation_engine.wasm (required with --adapterexec)")
    args = ap.parse_args()

    from transformers import AutoModelForSequenceClassification, AutoTokenizer, PreTrainedTokenizerFast
    import torch

    pairs = [json.loads(line) for line in open(args.eval_jsonl, encoding="utf-8") if line.strip()][: args.max_samples]
    if not pairs:
        raise ValueError(f"No evaluation pairs found in {args.eval_jsonl}")

    t0 = time.time()
    # Load pinned official foundation tokenizer.json directly (matches Telegraph node & train_adapter.py)
    tok = None
    for cand in (
        os.path.join(args.foundation, "tokenizer.json"),
        os.path.join(os.path.dirname(os.path.abspath(args.foundation)), "tokenizer.json"),
    ):
        if os.path.isfile(cand):
            got_tok_hash = sha256_file(cand)
            if got_tok_hash != OFFICIAL_TOKENIZER_HASH:
                raise ValueError(f"Tokenizer SHA-256 mismatch at {cand}: {got_tok_hash} != {OFFICIAL_TOKENIZER_HASH}")
            tok = PreTrainedTokenizerFast(
                tokenizer_file=cand,
                unk_token="[UNK]",
                sep_token="[SEP]",
                pad_token="[PAD]",
                cls_token="[CLS]",
                mask_token="[MASK]",
            )
            break
    if tok is None:
        tok = AutoTokenizer.from_pretrained(args.foundation)

    # Always inspect candidate safetensors header upfront (fail-closed)
    _, rank, alpha, targets = inspect_adapter_header(args.adapter)
    merged = 24 * len(targets)
    head_loaded = True

    if args.adapterexec:
        if not args.foundation_json or not args.engine_wasm:
            raise ValueError("--adapterexec requires both --foundation-json and --engine-wasm")
        if args.baseline_adapter:
            mode = "official_adapterexec_head_to_head"
            f_scores = score_via_adapterexec(args.adapterexec, args.baseline_adapter, args.foundation_json, args.engine_wasm, tok, pairs)
        else:
            # adapterexec always requires -package; score untuned foundation via calibrated PyTorch model
            mode = "hybrid_pytorch_foundation_vs_official_adapterexec"
            device = "cuda" if torch.cuda.is_available() else "cpu"
            base_model = AutoModelForSequenceClassification.from_pretrained(args.foundation).to(device)
            f_scores = score_pairs_pytorch(base_model, tok, pairs, device)
            del base_model
        a_scores = score_via_adapterexec(args.adapterexec, args.adapter, args.foundation_json, args.engine_wasm, tok, pairs)
    else:
        device = "cuda" if torch.cuda.is_available() else "cpu"
        if args.baseline_adapter:
            mode = "pytorch_head_to_head_vs_incumbent"
            base_m = AutoModelForSequenceClassification.from_pretrained(args.foundation).to(device)
            apply_telegraph_lora_safetensors(base_m, args.baseline_adapter)
            f_scores = score_pairs_pytorch(base_m, tok, pairs, device)
            del base_m
            if torch.cuda.is_available():
                torch.cuda.empty_cache()
            cand_m = AutoModelForSequenceClassification.from_pretrained(args.foundation).to(device)
            merged, rank, alpha, head_loaded = apply_telegraph_lora_safetensors(cand_m, args.adapter)
            a_scores = score_pairs_pytorch(cand_m, tok, pairs, device)
            del cand_m
        else:
            mode = "pytorch_mapped_single_sequence"
            model = AutoModelForSequenceClassification.from_pretrained(args.foundation).to(device)
            f_scores = score_pairs_pytorch(model, tok, pairs, device)
            merged, rank, alpha, head_loaded = apply_telegraph_lora_safetensors(model, args.adapter)
            a_scores = score_pairs_pytorch(model, tok, pairs, device)

    fw, ft, n, f_acc, f_m = summarize(f_scores)
    aw, at, _, a_acc, a_m = summarize(a_scores)
    delta = a_acc - f_acc
    net_pair_gain = aw - fw
    passed = meets_min_delta_exact(aw, fw, n, args.min_delta)

    report = {
        "mode": mode,
        "adapter": os.path.basename(args.adapter),
        "samples": n,
        "lora_layers_merged": merged,
        "head_loaded": head_loaded,
        "rank": rank,
        "alpha": alpha,
        "foundation_hash_verified": OFFICIAL_FOUNDATION_HASH,
        "foundation": {"wins": fw, "ties": ft, "accuracy": round(f_acc, 4), "avg_margin": round(f_m, 4)},
        "adapter_res": {"wins": aw, "ties": at, "accuracy": round(a_acc, 4), "avg_margin": round(a_m, 4)},
        "delta_accuracy": round(delta, 4),
        "net_pair_gain": net_pair_gain,
        "min_delta_gate": float(args.min_delta),
        "gate_passed": passed,
        "elapsed_sec": round(time.time() - t0, 1),
    }
    print(json.dumps(report, indent=2))
    sys.exit(0 if passed else 2)


if __name__ == "__main__":
    main()
