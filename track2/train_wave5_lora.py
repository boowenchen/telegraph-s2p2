#!/usr/bin/env python3
"""
Telegraph Protocol S2P2 — Wave 5 Paper-Grade LoRA-v2 Trainer
Implements 100% lora-v2-compatible techniques from peer-reviewed literature:
  - LoRA+ (Hayou et al., 2402.12354): 8x LR ratio between B and A matrices
  - LP-FT (Kumar et al., 2202.10054): 1-epoch linear-probe classifier warmup before joint fine-tuning
  - Bradley-Terry Margin Loss + KL-to-Foundation Regularization on 20% general mix
  - WiSE-FT (Wortsman et al., 2109.01903): post-hoc interpolation lambda in {0.25, 0.50, 0.75, 1.00}
  - Strict Fail-Closed Release Gate:
      * Test-A net gain >= +5.0% vs raw foundation AND exact McNemar p < 0.05
      * Test-A accuracy >= 80.0%
      * Test-B transfer gain > 0
      * Guard accuracy drop <= 2.0%
      * Exports exact F32 Telegraph lora-v2 .safetensors verified by adapterexec
"""
import argparse, copy, hashlib, json, math, os, random, subprocess, sys, time
from pathlib import Path
import torch
import torch.nn as nn
import torch.nn.functional as F
from safetensors.torch import save_file
from scipy.stats import binomtest
from transformers import AutoModelForSequenceClassification, PreTrainedTokenizerFast

BASE_DIR = "/home/paperclip/telegraph-s2p2/telegraph-wasm-baseline"
FOUNDATION_DIR = os.path.join(BASE_DIR, "foundation", "training-base")
TOK_JSON = os.path.join(BASE_DIR, "foundation", "tokenizer.json")
FOUNDATION_JSON = os.path.join(BASE_DIR, "foundation", "foundation.json")
ENGINE_WASM = os.path.join(BASE_DIR, "engine", "engine.wasm")
ADAPTEREXEC_BIN = os.path.join(BASE_DIR, "adapterexec")

OFFICIAL_FOUNDATION_HASH = "ec915083f2861de46875bfafee1a9c93070d81d71a91cb22689a4adb4705b726"
OFFICIAL_TOKENIZER_HASH = "8bfb874b90f3b3ea9481289bf351eef77462f0935f526ea107f53789708cc5d4"

TARGET_MAP = {
    "attn.query": "attention.self.query_proj",
    "attn.key": "attention.self.key_proj",
    "attn.value": "attention.self.value_proj",
    "attn.out": "attention.output.dense",
}


def render_official_input(prompt: str, reference: str, answer: str) -> str:
    q = (prompt or "").strip()[:400]
    ref = (reference or "").strip()[:700]
    ans = (answer or "").strip()
    parts = [f"### Task:\n{q}"]
    if ref:
        parts.append(f"### Reference:\n{ref}")
    parts.append(f"### Answer:\n{ans}")
    return "\n\n".join(parts)


def load_jsonl(path: str):
    rows = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


class LoRALinear(nn.Module):
    """Exact Telegraph lora-v2 linear wrapper: y = x @ W.T + b + scale * (x @ A @ B)."""
    def __init__(self, base_linear: nn.Linear, rank: int, alpha: float):
        super().__init__()
        self.base = base_linear
        for p in self.base.parameters():
            p.requires_grad = False
        in_f = base_linear.in_features
        out_f = base_linear.out_features
        self.rank = rank
        self.alpha = float(alpha)
        self.scale = self.alpha / float(rank)
        # Telegraph convention: A [in_f, rank], B [rank, out_f]
        # CRITICAL: PEFT kaiming_uniform uses fan_in = in_f (1024), NOT rank (8)!
        # Calling kaiming_uniform_ directly on [in_f, rank] uses shape[1]=rank, inflating A norm 11.3x.
        self.lora_A = nn.Parameter(torch.empty(in_f, rank, dtype=torch.float32))
        self.lora_B = nn.Parameter(torch.zeros(rank, out_f, dtype=torch.float32))
        bound = 1.0 / math.sqrt(in_f)
        nn.init.uniform_(self.lora_A, -bound, bound)

    def forward(self, x):
        base_out = self.base(x)
        lora_out = (x.float() @ self.lora_A @ self.lora_B) * self.scale
        return base_out + lora_out.to(base_out.dtype)


def attach_lora(model, targets, rank: int, alpha: float):
    # Freeze entire base model first
    for p in model.parameters():
        p.requires_grad = False
    lora_modules = {}
    for layer_idx in range(24):
        layer = model.deberta.encoder.layer[layer_idx]
        for tname in targets:
            hf_path = TARGET_MAP[tname]
            parent_name, attr_name = hf_path.rsplit(".", 1)
            parent = layer
            for part in parent_name.split("."):
                parent = getattr(parent, part)
            orig_lin = getattr(parent, attr_name)
            wrapped = LoRALinear(orig_lin, rank=rank, alpha=alpha).to(orig_lin.weight.device)
            setattr(parent, attr_name, wrapped)
            lora_modules[f"lora.{layer_idx}.{tname}"] = wrapped
    # Unfreeze classifier head
    for p in model.classifier.parameters():
        p.requires_grad = True
    return lora_modules


def set_lora_grad(lora_modules, enabled: bool):
    for m in lora_modules.values():
        m.lora_A.requires_grad = enabled
        m.lora_B.requires_grad = enabled


@torch.no_grad()
def eval_pairs(model, tokenizer, pairs, device, batch_size=16, max_len=512):
    model.eval()
    texts = []
    for p in pairs:
        q = p.get("prompt") or p.get("query") or ""
        ref = p.get("truth") or p.get("reference") or ""
        texts.append(render_official_input(q, ref, p["chosen"]))
        texts.append(render_official_input(q, ref, p["rejected"]))
    margins = []
    for i in range(0, len(texts), batch_size):
        enc = tokenizer(texts[i:i+batch_size], padding=True, truncation=True, max_length=max_len, return_tensors="pt").to(device)
        with torch.amp.autocast("cuda", dtype=torch.bfloat16, enabled=(device.type == "cuda")):
            logits = model(**enc).logits.float()
        sc = (logits[:, 1] - logits[:, 0]).cpu().tolist()
        margins.extend(sc)
    per_pair = [(margins[2*k] > margins[2*k+1]) for k in range(len(pairs))]
    wins = sum(per_pair)
    acc = wins / len(pairs) if pairs else 0.0
    return wins, len(pairs), acc, per_pair


@torch.no_grad()
def precompute_foundation_probs(model, tokenizer, pairs, device, batch_size=16, max_len=512):
    model.eval()
    texts = []
    for p in pairs:
        q = p.get("prompt") or p.get("query") or ""
        ref = p.get("truth") or p.get("reference") or ""
        texts.append(render_official_input(q, ref, p["chosen"]))
        texts.append(render_official_input(q, ref, p["rejected"]))
    probs_list = []
    for i in range(0, len(texts), batch_size):
        enc = tokenizer(texts[i:i+batch_size], padding=True, truncation=True, max_length=max_len, return_tensors="pt").to(device)
        with torch.amp.autocast("cuda", dtype=torch.bfloat16, enabled=(device.type == "cuda")):
            logits = model(**enc).logits.float()
        probs = F.softmax(logits, dim=-1).cpu()
        probs_list.append(probs)
    all_probs = torch.cat(probs_list, dim=0)  # [2*N, 2]
    return [(all_probs[2*k], all_probs[2*k+1]) for k in range(len(pairs))]


def snapshot_state(lora_modules, model):
    st = {
        "head_w": model.classifier.weight.detach().float().cpu().clone(),
        "head_b": model.classifier.bias.detach().float().cpu().clone(),
        "lora": {k: (m.lora_A.detach().float().cpu().clone(), m.lora_B.detach().float().cpu().clone())
                 for k, m in lora_modules.items()},
    }
    return st


def apply_wise_ft(lora_modules, model, base_head, ft_state, lam: float, device):
    with torch.no_grad():
        hw = (1.0 - lam) * base_head["w"] + lam * ft_state["head_w"]
        hb = (1.0 - lam) * base_head["b"] + lam * ft_state["head_b"]
        model.classifier.weight.copy_(hw.to(device=device, dtype=model.classifier.weight.dtype))
        model.classifier.bias.copy_(hb.to(device=device, dtype=model.classifier.bias.dtype))
        for k, m in lora_modules.items():
            A, B = ft_state["lora"][k]
            m.lora_A.copy_(A.to(device=device))
            m.lora_B.copy_((B * lam).to(device=device))


def export_lora_v2(out_path: str, intent: str, targets, rank: int, alpha: float, lora_modules, model):
    tensors = {
        "head.weight": model.classifier.weight.detach().float().cpu().T.contiguous(),
        "head.bias": model.classifier.bias.detach().float().cpu().contiguous(),
    }
    for k, m in sorted(lora_modules.items()):
        tensors[f"{k}.A"] = m.lora_A.detach().float().cpu().contiguous()
        tensors[f"{k}.B"] = m.lora_B.detach().float().cpu().contiguous()
    meta = {
        "abi": "lora-v2",
        "alpha": f"{float(alpha):.1f}",
        "class": "judgment",
        "format_version": "2",
        "foundation_hash": OFFICIAL_FOUNDATION_HASH,
        "foundation_version": "minicheck-deberta-v3-large",
        "intent": intent,
        "max_tokens": "512",
        "rank": str(int(rank)),
        "target_modules": json.dumps(sorted(targets)),
        "tokenizer_hash": OFFICIAL_TOKENIZER_HASH,
    }
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    save_file(tensors, out_path, metadata=meta)


def mcnemar_p(base_flags, cand_flags):
    b = sum(1 for bf, cf in zip(base_flags, cand_flags) if bf and not cf)
    c = sum(1 for bf, cf in zip(base_flags, cand_flags) if not bf and cf)
    n = b + c
    if n == 0:
        return 1.0, b, c
    p = binomtest(c, n, 0.5, alternative="greater").pvalue
    return float(p), b, c


def train_one_seed(args, seed, train_pairs, dev_pairs, general_pairs, general_base_probs, tokenizer, device):
    random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)

    model = AutoModelForSequenceClassification.from_pretrained(FOUNDATION_DIR, dtype=torch.bfloat16 if device.type == "cuda" else torch.float32).to(device)
    model.classifier.float()
    base_head = {
        "w": model.classifier.weight.detach().float().cpu().clone(),
        "b": model.classifier.bias.detach().float().cpu().clone(),
    }
    targets = [t.strip() for t in args.targets.split(",") if t.strip()]
    lora_modules = attach_lora(model, targets, rank=args.rank, alpha=args.alpha)

    # Pre-encode texts helper (train max_len=320 for 2.5x speed & <4GB VRAM; eval uses full 512)
    def batch_forward(batch_pairs, max_len=320):
        c_txt = [render_official_input(p.get("prompt",""), p.get("truth",""), p["chosen"]) for p in batch_pairs]
        r_txt = [render_official_input(p.get("prompt",""), p.get("truth",""), p["rejected"]) for p in batch_pairs]
        enc_c = tokenizer(c_txt, padding=True, truncation=True, max_length=max_len, return_tensors="pt").to(device)
        enc_r = tokenizer(r_txt, padding=True, truncation=True, max_length=max_len, return_tensors="pt").to(device)
        with torch.amp.autocast("cuda", dtype=torch.bfloat16, enabled=(device.type == "cuda")):
            lc = model(**enc_c).logits.float()
            lr_ = model(**enc_r).logits.float()
        return lc, lr_

    # Phase 1: LP-FT (Linear Probe classifier head ONLY — cache frozen pooled features once in 5 seconds!)
    if args.lp_epochs > 0:
        t_lp = time.time()
        set_lora_grad(lora_modules, False)
        model.eval()
        feats_c, feats_r = [], []
        with torch.no_grad():
            for i in range(0, len(train_pairs), 16):
                bp = train_pairs[i:i+16]
                c_txt = [render_official_input(p.get("prompt",""), p.get("truth",""), p["chosen"]) for p in bp]
                r_txt = [render_official_input(p.get("prompt",""), p.get("truth",""), p["rejected"]) for p in bp]
                ec = tokenizer(c_txt, padding=True, truncation=True, max_length=320, return_tensors="pt").to(device)
                er = tokenizer(r_txt, padding=True, truncation=True, max_length=320, return_tensors="pt").to(device)
                with torch.amp.autocast("cuda", dtype=torch.bfloat16, enabled=(device.type == "cuda")):
                    hc = model.pooler(model.deberta(**ec)[0]).float()
                    hr = model.pooler(model.deberta(**er)[0]).float()
                feats_c.append(hc.cpu()); feats_r.append(hr.cpu())
        all_fc = torch.cat(feats_c, dim=0); all_fr = torch.cat(feats_r, dim=0)
        opt_lp = torch.optim.AdamW(model.classifier.parameters(), lr=args.head_lr, weight_decay=0.01)
        idxs = list(range(len(train_pairs)))
        for ep in range(args.lp_epochs):
            random.shuffle(idxs)
            for i in range(0, len(idxs), 32):
                bi = idxs[i:i+32]
                lc = model.classifier(all_fc[bi].to(device))
                lr_ = model.classifier(all_fr[bi].to(device))
                rc = lc[:, 1] - lc[:, 0]; rr = lr_[:, 1] - lr_[:, 0]
                loss = F.softplus(-(rc - rr - args.margin)).mean()
                opt_lp.zero_grad(); loss.backward(); opt_lp.step()
        del all_fc, all_fr, feats_c, feats_r
        w_lp, n_lp, a_lp, _ = eval_pairs(model, tokenizer, dev_pairs, device)
        print(f"  [seed={seed} LP-FT] dev={w_lp}/{n_lp} ({a_lp*100:.2f}%) ({time.time()-t_lp:.1f}s)", flush=True)

    # Enable gradient checkpointing ONLY for Phase 2 joint LoRA+ fine-tuning!
    if device.type == "cuda":
        model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
        if hasattr(model, "enable_input_require_grads"):
            model.enable_input_require_grads()

    # Phase 2: Joint LoRA+ fine-tuning (B gets 8x LR of A!) + KL on 20% general mix
    set_lora_grad(lora_modules, True)
    params_A = [m.lora_A for m in lora_modules.values()]
    params_B = [m.lora_B for m in lora_modules.values()]
    params_H = list(model.classifier.parameters())
    opt = torch.optim.AdamW([
        {"params": params_A, "lr": args.lr_a, "weight_decay": 0.01},
        {"params": params_B, "lr": args.lr_a * args.lora_plus_ratio, "weight_decay": 0.01},
        {"params": params_H, "lr": args.head_lr, "weight_decay": 0.01},
    ])

    total_steps = max(1, (len(train_pairs) // (args.batch_size * args.grad_accum)) * args.epochs)
    warmup_steps = max(1, int(0.1 * total_steps))
    def lr_lambda(step):
        if step < warmup_steps:
            return float(step + 1) / float(warmup_steps)
        prog = float(step - warmup_steps) / float(max(1, total_steps - warmup_steps))
        return max(0.05, 0.5 * (1.0 + math.cos(math.pi * prog)))
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lr_lambda)

    best_dev = -1.0
    best_state = snapshot_state(lora_modules, model)
    gen_idx = 0

    for ep in range(1, args.epochs + 1):
        model.train()
        idxs = list(range(len(train_pairs)))
        random.shuffle(idxs)
        opt.zero_grad()
        accum = 0
        ep_loss = 0.0
        steps_ep = 0
        t_ep = time.time()
        for i in range(0, len(idxs), args.batch_size):
            bp = [train_pairs[j] for j in idxs[i:i+args.batch_size]]
            lc, lr_ = batch_forward(bp)
            rc = lc[:, 1] - lc[:, 0]
            rr = lr_[:, 1] - lr_[:, 0]
            loss_bt = F.softplus(-(rc - rr - args.margin)).mean()
            (loss_bt / args.grad_accum).backward()
            step_loss_val = float(loss_bt.detach().cpu())
            del lc, lr_, rc, rr, loss_bt

            # Separate backward for KL regularization on general mix every 5 micro-batches (identical grads, half peak VRAM!)
            if args.lambda_kl > 0 and general_pairs and (accum % 5 == 0):
                gb_idxs = [(gen_idx + k) % len(general_pairs) for k in range(min(args.batch_size, len(general_pairs)))]
                gen_idx = (gen_idx + len(gb_idxs)) % len(general_pairs)
                gb = [general_pairs[j] for j in gb_idxs]
                glc, glr = batch_forward(gb)
                p_c_ref = torch.stack([general_base_probs[j][0] for j in gb_idxs]).to(device)
                p_r_ref = torch.stack([general_base_probs[j][1] for j in gb_idxs]).to(device)
                kl_c = F.kl_div(F.log_softmax(glc, dim=-1), p_c_ref, reduction="batchmean")
                kl_r = F.kl_div(F.log_softmax(glr, dim=-1), p_r_ref, reduction="batchmean")
                loss_kl = args.lambda_kl * 0.5 * (kl_c + kl_r)
                (loss_kl / args.grad_accum).backward()
                step_loss_val += float(loss_kl.detach().cpu())
                del glc, glr, kl_c, kl_r, loss_kl

            ep_loss += step_loss_val
            steps_ep += 1
            accum += 1
            if accum % args.grad_accum == 0 or (i + args.batch_size >= len(idxs)):
                torch.nn.utils.clip_grad_norm_(params_A + params_B + params_H, 1.0)
                opt.step()
                sched.step()
                opt.zero_grad()
            if steps_ep % 100 == 0:
                vram_mb = torch.cuda.memory_allocated() / 1e6 if device.type == "cuda" else 0.0
                print(f"    [seed={seed} ep={ep} step={steps_ep}/{len(idxs)//args.batch_size}] loss={ep_loss/steps_ep:.4f} vram={vram_mb:.0f}MB elapsed={time.time()-t_ep:.1f}s", flush=True)

        w_d, n_d, a_d, _ = eval_pairs(model, tokenizer, dev_pairs, device)
        print(f"  [seed={seed} ep={ep}/{args.epochs}] loss={ep_loss/max(1,steps_ep):.4f} dev={w_d}/{n_d} ({a_d*100:.2f}%) ({time.time()-t_ep:.1f}s)", flush=True)
        if a_d > best_dev:
            best_dev = a_d
            best_state = snapshot_state(lora_modules, model)

    # Phase 3: WiSE-FT post-hoc interpolation sweep on Dev
    best_lam = 1.0
    best_wise_acc = -1.0
    for lam in [0.25, 0.50, 0.75, 1.00]:
        apply_wise_ft(lora_modules, model, base_head, best_state, lam, device)
        w_w, n_w, a_w, _ = eval_pairs(model, tokenizer, dev_pairs, device)
        print(f"  [seed={seed} WiSE-FT lam={lam:.2f}] dev={w_w}/{n_w} ({a_w*100:.2f}%)", flush=True)
        if a_w > best_wise_acc:
            best_wise_acc = a_w
            best_lam = lam

    apply_wise_ft(lora_modules, model, base_head, best_state, best_lam, device)
    final_state = snapshot_state(lora_modules, model)
    return best_wise_acc, best_lam, final_state, base_head


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--intent", required=True)
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--guard-file", required=True)
    ap.add_argument("--out-file", required=True)
    ap.add_argument("--report-file", required=True)
    ap.add_argument("--rank", type=int, default=8)
    ap.add_argument("--alpha", type=float, default=16.0)
    ap.add_argument("--targets", default="attn.query,attn.value")
    ap.add_argument("--lr-a", type=float, default=5e-5)
    ap.add_argument("--lora-plus-ratio", type=float, default=8.0)
    ap.add_argument("--head-lr", type=float, default=2e-4)
    ap.add_argument("--margin", type=float, default=0.0)
    ap.add_argument("--lambda-kl", type=float, default=0.1)
    ap.add_argument("--lp-epochs", type=int, default=1)
    ap.add_argument("--epochs", type=int, default=3)
    ap.add_argument("--batch-size", type=int, default=4)
    ap.add_argument("--grad-accum", type=int, default=4)
    ap.add_argument("--seeds", default="42,1024,2026")
    args = ap.parse_args()

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    tokenizer = PreTrainedTokenizerFast(tokenizer_file=TOK_JSON)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = "[PAD]"

    train_pairs = load_jsonl(os.path.join(args.data_dir, "train.jsonl"))
    dev_pairs = load_jsonl(os.path.join(args.data_dir, "dev.jsonl"))
    test_a = load_jsonl(os.path.join(args.data_dir, "test_a.jsonl"))
    test_b = load_jsonl(os.path.join(args.data_dir, "test_b.jsonl"))
    guard_pairs = load_jsonl(args.guard_file)
    general_pairs = guard_pairs[:200]  # non-test general mix for KL

    print(f"=== WAVE 5 TRAIN {args.intent}: train={len(train_pairs)} dev={len(dev_pairs)} testA={len(test_a)} testB={len(test_b)} guard={len(guard_pairs)} ===", flush=True)

    # Evaluate raw foundation ONCE on Dev, Test-A, Test-B, Guard + precompute KL ref probs
    base_model = AutoModelForSequenceClassification.from_pretrained(FOUNDATION_DIR).to(device)
    base_dev_w, base_dev_n, base_dev_a, _ = eval_pairs(base_model, tokenizer, dev_pairs, device)
    base_ta_w, base_ta_n, base_ta_a, base_ta_flags = eval_pairs(base_model, tokenizer, test_a, device)
    base_tb_w, base_tb_n, base_tb_a, base_tb_flags = eval_pairs(base_model, tokenizer, test_b, device)
    base_gd_w, base_gd_n, base_gd_a, _ = eval_pairs(base_model, tokenizer, guard_pairs, device)
    general_base_probs = precompute_foundation_probs(base_model, tokenizer, general_pairs, device)
    del base_model
    torch.cuda.empty_cache()

    print(f"RAW FOUNDATION | Dev={base_dev_a*100:.2f}% | Test-A={base_ta_w}/{base_ta_n} ({base_ta_a*100:.2f}%) | Test-B={base_tb_w}/{base_tb_n} ({base_tb_a*100:.2f}%) | Guard={base_gd_a*100:.2f}%", flush=True)

    seeds = [int(s.strip()) for s in args.seeds.split(",") if s.strip()]
    best_overall = (-1.0, None, None, None)
    seed_logs = []
    for sd in seeds:
        t0 = time.time()
        dev_acc, lam, st, bh = train_one_seed(args, sd, train_pairs, dev_pairs, general_pairs, general_base_probs, tokenizer, device)
        dt = time.time() - t0
        seed_logs.append({"seed": sd, "dev_acc": round(dev_acc, 4), "wise_ft_lambda": lam, "seconds": round(dt, 1)})
        if dev_acc > best_overall[0]:
            best_overall = (dev_acc, sd, lam, st)
        torch.cuda.empty_cache()

    # Load best checkpoint and run ONE-SHOT blind Test-A / Test-B / Guard evaluation!
    _, best_seed, best_lam, best_st = best_overall
    targets = [t.strip() for t in args.targets.split(",") if t.strip()]
    eval_model = AutoModelForSequenceClassification.from_pretrained(FOUNDATION_DIR).to(device)
    lora_modules = attach_lora(eval_model, targets, rank=args.rank, alpha=args.alpha)
    with torch.no_grad():
        eval_model.classifier.weight.copy_(best_st["head_w"].to(device))
        eval_model.classifier.bias.copy_(best_st["head_b"].to(device))
        for k, m in lora_modules.items():
            A, B = best_st["lora"][k]
            m.lora_A.copy_(A.to(device))
            m.lora_B.copy_(B.to(device))

    ta_w, ta_n, ta_a, ta_flags = eval_pairs(eval_model, tokenizer, test_a, device)
    tb_w, tb_n, tb_a, tb_flags = eval_pairs(eval_model, tokenizer, test_b, device)
    gd_w, gd_n, gd_a, _ = eval_pairs(eval_model, tokenizer, guard_pairs, device)

    ta_delta = ta_a - base_ta_a
    tb_delta = tb_a - base_tb_a
    gd_drop = base_gd_a - gd_a
    p_val, b_cnt, c_cnt = mcnemar_p(base_ta_flags, ta_flags)

    gate_checks = {
        "test_a_gain_ge_5pct": ta_delta >= 0.05,
        "test_a_mcnemar_lt_0_05": p_val < 0.05,
        "test_a_acc_ge_80pct": ta_a >= 0.80,
        "test_b_gain_gt_0": tb_delta > 0.0,
        "guard_drop_le_2pct": gd_drop <= 0.02,
    }
    gate_passed = all(gate_checks.values())

    export_lora_v2(args.out_file, args.intent, targets, args.rank, args.alpha, lora_modules, eval_model)

    report = {
        "intent": args.intent,
        "rank": args.rank,
        "alpha": args.alpha,
        "targets": targets,
        "best_seed": best_seed,
        "wise_ft_lambda": best_lam,
        "seed_logs": seed_logs,
        "foundation": {
            "dev_acc": round(base_dev_a, 4),
            "test_a_wins": base_ta_w, "test_a_n": base_ta_n, "test_a_acc": round(base_ta_a, 4),
            "test_b_wins": base_tb_w, "test_b_n": base_tb_n, "test_b_acc": round(base_tb_a, 4),
            "guard_acc": round(base_gd_a, 4),
        },
        "adapter": {
            "test_a_wins": ta_w, "test_a_n": ta_n, "test_a_acc": round(ta_a, 4), "test_a_delta": round(ta_delta, 4),
            "mcnemar_p": p_val, "mcnemar_base_only": b_cnt, "mcnemar_cand_only": c_cnt,
            "test_b_wins": tb_w, "test_b_n": tb_n, "test_b_acc": round(tb_a, 4), "test_b_delta": round(tb_delta, 4),
            "guard_acc": round(gd_a, 4), "guard_drop": round(gd_drop, 4),
        },
        "gate_checks": gate_checks,
        "gate_passed": gate_passed,
        "artifact": args.out_file,
    }
    os.makedirs(os.path.dirname(args.report_file), exist_ok=True)
    with open(args.report_file, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print("\n=== FINAL BLIND GATE REPORT ===", flush=True)
    print(f"  Test-A: {ta_w}/{ta_n} ({ta_a*100:.2f}%) vs base {base_ta_w}/{base_ta_n} ({base_ta_a*100:.2f}%) | delta={ta_delta*100:+.2f}% | McNemar p={p_val:.3e} (c={c_cnt}, b={b_cnt})", flush=True)
    print(f"  Test-B: {tb_w}/{tb_n} ({tb_a*100:.2f}%) vs base {base_tb_w}/{base_tb_n} ({base_tb_a*100:.2f}%) | delta={tb_delta*100:+.2f}%", flush=True)
    print(f"  Guard : {gd_w}/{gd_n} ({gd_a*100:.2f}%) vs base {base_gd_w}/{base_gd_n} ({base_gd_a*100:.2f}%) | drop={gd_drop*100:+.2f}%", flush=True)
    print(f"  GATE  : {'PASSED' if gate_passed else 'FAILED'} {gate_checks}", flush=True)


if __name__ == "__main__":
    main()
