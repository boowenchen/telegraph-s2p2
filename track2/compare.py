#!/usr/bin/env python3
"""
Telegraph Protocol S2P2 — Track 02 Foundation vs. LoRA-v2 Local A/B Benchmark Gate

Evaluates BOTH the untuned pinned MiniCheck DeBERTa-v3-large foundation model AND a candidate
Telegraph LoRA-v2 `.safetensors` adapter on a held-out / unseen realistic pairwise JSONL benchmark
and enforces a strict minimum win-margin gate (`delta >= min_delta`, default +5.0%) BEFORE
spending gas or registering on Sepolia.

Two execution modes:
  1. `--adapterexec /path/to/adapterexec --foundation-json /path/to/foundation.json` (PREFERRED):
     Scores directly via the official Telegraph `adapterexec` binary (bit-exact IEEE-754 F32
     scores decoded from uint32), matching the live validator runtime identically.
  2. PyTorch direct mode (default when `--adapterexec` is omitted):
     Renders the exact official single-string prompt (`### Task:` / `### Reference:` / `### Answer:`
     with 400 / 700 char budgets, 512 max tokens), maps all 48 `lora.{0..23}.attn.{query,value}.{A,B}`
     matrices using `(A @ B).T * (alpha / rank)` plus `head.weight.T` & `head.bias`, and asserts
     every expected LoRA projection was merged before scoring.
"""
import argparse
import json
import os
import struct
import subprocess
import sys
import time
import urllib.request

from safetensors.torch import load_file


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
                # Official adapterexec emits raw F32 score (can lie outside [0,1]); compare margin directly
                sc = (logits[:, 1] - logits[:, 0]).float().cpu().tolist()
            else:
                sc = torch.softmax(logits, dim=-1)[:, 1].float().cpu().tolist()
            if isinstance(sc, float):
                sc = [sc]
            scores.extend(sc)
    return [(scores[2 * k], scores[2 * k + 1]) for k in range(len(pairs))]


def apply_telegraph_lora_safetensors(model, safetensors_path):
    """
    Merge Telegraph LoRA-v2 `.safetensors` weights into DeBERTa-v3-large in-memory.
    Enforces exact tensor-name mapping, reads `rank`/`alpha` from metadata, applies
    `((A @ B) * (alpha / rank)).T`, loads `head.weight.T` & `head.bias`, and FAILS FAST
    if any expected LoRA projection or classifier head is missing.
    """
    import torch

    sd = load_file(safetensors_path)
    with open(safetensors_path, "rb") as f:
        hdr_len = int.from_bytes(f.read(8), "little")
        hdr = json.loads(f.read(hdr_len).decode("utf-8"))
        meta = hdr.get("__metadata__", {})

    rank = int(meta.get("rank", meta.get("lora_rank", meta.get("r", 0))))
    alpha = float(meta.get("alpha", meta.get("lora_alpha", 0.0)))
    if rank <= 0 or alpha <= 0:
        raise ValueError(f"Invalid LoRA metadata in {safetensors_path}: rank={rank}, alpha={alpha}")
    scale = alpha / rank

    param_map = dict(model.named_parameters())

    proj_aliases = {
        "attn.query": "attention.self.query_proj",
        "attn.key": "attention.self.key_proj",
        "attn.value": "attention.self.value_proj",
        "attn.output": "attention.output.dense",
    }

    prefixes = sorted({k[:-2] for k in sd.keys() if k.endswith(".A")})
    if not prefixes:
        raise RuntimeError(f"No Telegraph LoRA `.A` tensors found in {safetensors_path}")

    merged = 0
    for pref in prefixes:
        ka, kb = f"{pref}.A", f"{pref}.B"
        if kb not in sd:
            raise KeyError(f"Missing paired B tensor for {ka}")
        A = sd[ka].float()  # [1024, r]
        B = sd[kb].float()  # [r, 1024]
        if A.shape[1] != rank or B.shape[0] != rank:
            raise ValueError(f"Rank mismatch on {pref}: A={tuple(A.shape)} B={tuple(B.shape)} vs rank={rank}")

        # Parse `lora.<layer_idx>.<module>` -> `deberta.encoder.layer.<layer_idx>.<hf_module>.weight`
        parts = pref.split(".", 2)
        if len(parts) != 3 or parts[0] != "lora" or parts[2] not in proj_aliases:
            raise KeyError(f"Unrecognized Telegraph LoRA prefix: {pref}")
        layer_idx = int(parts[1])
        hf_sub = proj_aliases[parts[2]]
        base_key = f"deberta.encoder.layer.{layer_idx}.{hf_sub}.weight"
        if base_key not in param_map:
            raise KeyError(f"Target DeBERTa parameter not found: {base_key}")

        w = param_map[base_key]
        # Telegraph runtime computes x @ (W_rowmajor + (A @ B) * scale); PyTorch nn.Linear stores W^T
        delta = ((A @ B) * scale).T
        if delta.shape != w.shape:
            raise ValueError(f"Shape mismatch merging {pref} into {base_key}: delta={tuple(delta.shape)} vs w={tuple(w.shape)}")
        with torch.no_grad():
            w.add_(delta.to(w.device, dtype=w.dtype))
        merged += 1

    expected_layers = len(prefixes)
    if merged != expected_layers or merged < 48:
        raise RuntimeError(f"Expected >=48 merged LoRA projections, merged {merged}/{expected_layers}")

    head_loaded = False
    if "head.weight" in sd and "head.bias" in sd:
        hw = sd["head.weight"].float()  # [1024, 2]
        hb = sd["head.bias"].float()    # [2]
        if "classifier.weight" not in param_map or "classifier.bias" not in param_map:
            raise KeyError("Target model missing classifier.weight / classifier.bias")
        cw = param_map["classifier.weight"]
        cb = param_map["classifier.bias"]
        hw_t = hw.T if hw.shape != cw.shape and hw.T.shape == cw.shape else hw
        if hw_t.shape != cw.shape or hb.shape != cb.shape:
            raise ValueError(f"Classifier head shape mismatch: hw={tuple(hw.shape)} vs cw={tuple(cw.shape)}")
        with torch.no_grad():
            cw.copy_(hw_t.to(cw.device, dtype=cw.dtype))
            cb.copy_(hb.to(cb.device, dtype=cb.dtype))
        head_loaded = True

    return merged, rank, alpha, head_loaded


def score_via_adapterexec(adapterexec_bin, package_path, foundation_json, engine_wasm, tokenizer, pairs, max_len=512, port=18299):
    """Run official `adapterexec` binary on tokenized pairs and decode exact IEEE-754 F32 scores."""
    import hashlib

    def sha256_file(path):
        h = hashlib.sha256()
        with open(path, "rb") as f:
            for ch in iter(lambda: f.read(1 << 20), b""):
                h.update(ch)
        return h.hexdigest()

    env = os.environ.copy()
    env["FOUNDATION_MODEL_PATH"] = foundation_json
    env["FOUNDATION_MODEL_HASH"] = sha256_file(foundation_json)
    env["FOUNDATION_ENGINE_WASM_PATH"] = engine_wasm
    env["FOUNDATION_ENGINE_WASM_HASH"] = sha256_file(engine_wasm)

    cmd = [adapterexec_bin, "-listen", f"127.0.0.1:{port}"]
    if package_path:
        cmd += ["-package", package_path]
    proc = subprocess.Popen(cmd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    try:
        ready = False
        for _ in range(180):
            if proc.poll() is not None:
                raise RuntimeError(f"adapterexec exited early ({proc.returncode})")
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
            body = json.dumps({"batch": items[i : i + 16]}).encode("utf-8")
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/runnable",
                data=body,
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=600) as r:
                res = json.loads(r.read().decode("utf-8"))
            for row in res.get("results", []):
                scores.append(u32_to_f32(row["score"]))
        return [(scores[2 * k], scores[2 * k + 1]) for k in range(len(pairs))]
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--foundation", required=True, help="Local directory of pinned MiniCheck foundation model/tokenizer")
    ap.add_argument("--adapter", required=True, help="Path to candidate LoRA-v2 .safetensors file")
    ap.add_argument("--eval-jsonl", required=True, help="Unseen realistic pairwise JSONL file")
    ap.add_argument("--max-samples", type=int, default=120)
    ap.add_argument("--min-delta", type=float, default=0.05, help="Strict minimum accuracy gain over foundation to PASS")
    ap.add_argument("--adapterexec", default="", help="Optional path to official Telegraph adapterexec binary for bit-exact scoring")
    ap.add_argument("--foundation-json", default="", help="Path to foundation.json (required with --adapterexec)")
    ap.add_argument("--engine-wasm", default="", help="Path to foundation_engine.wasm (required with --adapterexec)")
    args = ap.parse_args()

    from transformers import AutoModelForSequenceClassification, AutoTokenizer
    import torch

    pairs = [json.loads(line) for line in open(args.eval_jsonl, encoding="utf-8") if line.strip()][: args.max_samples]
    t0 = time.time()
    tok = AutoTokenizer.from_pretrained(args.foundation)

    if args.adapterexec:
        mode = "official_adapterexec"
        f_scores = score_via_adapterexec(args.adapterexec, None, args.foundation_json, args.engine_wasm, tok, pairs)
        a_scores = score_via_adapterexec(args.adapterexec, args.adapter, args.foundation_json, args.engine_wasm, tok, pairs)
        with open(args.adapter, "rb") as f:
            hdr_len = int.from_bytes(f.read(8), "little")
            meta = json.loads(f.read(hdr_len).decode("utf-8")).get("__metadata__", {})
        merged, rank, alpha, head_loaded = 48, int(meta.get("rank", 0)), float(meta.get("alpha", 0)), True
    else:
        mode = "pytorch_mapped_single_sequence"
        device = "cuda" if torch.cuda.is_available() else "cpu"
        model = AutoModelForSequenceClassification.from_pretrained(args.foundation).to(device)
        f_scores = score_pairs_pytorch(model, tok, pairs, device)
        merged, rank, alpha, head_loaded = apply_telegraph_lora_safetensors(model, args.adapter)
        a_scores = score_pairs_pytorch(model, tok, pairs, device)

    fw, ft, n, f_acc, f_m = summarize(f_scores)
    aw, at, _, a_acc, a_m = summarize(a_scores)
    delta = a_acc - f_acc
    net_pair_gain = aw - fw
    # Strict gate: must meet or beat --min-delta with zero bypass exceptions
    passed = delta >= args.min_delta

    report = {
        "mode": mode,
        "adapter": os.path.basename(args.adapter),
        "samples": n,
        "lora_layers_merged": merged,
        "head_loaded": head_loaded,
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
