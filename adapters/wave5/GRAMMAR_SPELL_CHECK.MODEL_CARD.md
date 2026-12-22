# Model Card — Wave 5 `GRAMMAR_SPELL_CHECK` Evaluator Adapter (`lora-v2`)

## Overview
- **Intent Family**: `GRAMMAR_SPELL_CHECK`
- **Artifact**: `wave5_GRAMMAR_SPELL_CHECK.safetensors` (3,162,928 bytes, F32 Telegraph `lora-v2`)
- **Ethereum Keccak-256**: `0x62080e7d28bd2fb08f2e6c4d05ee5ce18040583079542e3592206f845b25e94b`
- **Live Deterministic Endpoint**: `https://t2.sidecoo.com/run/wave5_GRAMMAR_SPELL_CHECK` (Cloudflare Named Tunnel -> official `adapterexec`)
- **Training Recipe**: `LoRA+` (8× B/A learning-rate ratio) + `LP-FT` (frozen-feature classifier warmup) + Bradley-Terry margin loss + KL-to-foundation regularization (`λ_KL=0.1` on 20% general mix) + `WiSE-FT` post-hoc interpolation (`λ=1.0`)
- **Architecture**: Rank `8`, Alpha `16.0`, Targets `attn.query, attn.value`, Best Seed `1024`

## Dataset & Licensing (Zero Track 03 Reuse)
- **Primary Benchmark**: BLiMP (Warstadt et al., TACL 2020 — 67 minimal-pair paradigms)
- **License**: `CC BY 4.0`
- **Split Protocol**: 57 in-domain paradigms (train/dev/Test-A); 10 held-out paradigms (Test-B OOD)
- **Contamination Separation**: 0 rows shared with Track 03 Eval Pool; all shortcut baselines (length, lexical overlap, bag-of-words) audited prior to training (`track2/wave5_dataset_audit.json`).

## Blind Evaluation Results (One-Shot Test-A / OOD Test-B / General Guard)

| Split | Raw Foundation (`deberta-v3-large`) | Wave 5 Adapter | Net Delta | Gate |
|---|---:|---:|---:|---|
| **Blind Test-A** (`n=400`) | 35.75% (143/400) | **84.75%** (339/400) | **+49.00%** | PASS (`>=80%`, `>=+5%`, McNemar `p=1.40e-41`) |
| **OOD Test-B** (`n=200`) | 42.50% (85/200) | **95.50%** (191/200) | **+53.00%** | PASS (`delta > 0`) |
| **General Guard** (`n=300`) | 50.33% | **59.00%** | **+8.67%** | PASS (`drop <= 2.0%`) |

- **Exact McNemar Contingency (Test-A)**: `foundation_only_correct=23`, `adapter_only_correct=219`, one-sided exact `p = 1.396e-41`.
- **Determinism (`adapterexec`)**: Live double-run parity verified on `https://t2.sidecoo.com/run/wave5_GRAMMAR_SPELL_CHECK` (`bit_exact_two_run_match=True`, latencies `[96475.0, 4074.2] ms`).

## Scope & Known Limitations
- Optimized strictly for pairwise judgment quality evaluation within `GRAMMAR_SPELL_CHECK` under Telegraph's 512-token DeBERTa-v3-large `lora-v2` interface.
- Inputs significantly longer than 512 tokens are truncated per official runtime rules; domain shifts outside the open benchmark taxonomy may revert toward foundation priors via WiSE-FT regularization.
