# Model Card — Wave 5 `FACT_CHECK` Evaluator Adapter (`lora-v2`)

## Overview
- **Intent Family**: `FACT_CHECK`
- **Artifact**: `wave5_FACT_CHECK.safetensors` (3,162,920 bytes, F32 Telegraph `lora-v2`)
- **Ethereum Keccak-256**: `0xfb3dca7dc5eb0e777defd51b06eb04b842fa6cb4f3c4c2a542eda846ff0295f6`
- **Live Deterministic Endpoint**: `https://t2.sidecoo.com/run/wave5_FACT_CHECK` (Cloudflare Named Tunnel -> official `adapterexec`)
- **Training Recipe**: `LoRA+` (8× B/A learning-rate ratio) + `LP-FT` (frozen-feature classifier warmup) + Bradley-Terry margin loss + KL-to-foundation regularization (`λ_KL=0.1` on 20% general mix) + `WiSE-FT` post-hoc interpolation (`λ=1.0`)
- **Architecture**: Rank `8`, Alpha `16.0`, Targets `attn.query, attn.value`, Best Seed `1024`

## Dataset & Licensing (Zero Track 03 Reuse)
- **Primary Benchmark**: VitaminC (Schuster et al., NAACL 2021 — Wikipedia revision fact-verification)
- **License**: `CC BY-SA 3.0`
- **Split Protocol**: Contrastive supports vs refutes pairs across held-out pages (Test-A) and unseen revisions (Test-B)
- **Contamination Separation**: 0 rows shared with Track 03 Eval Pool; all shortcut baselines (length, lexical overlap, bag-of-words) audited prior to training (`track2/wave5_dataset_audit.json`).

## Blind Evaluation Results (One-Shot Test-A / OOD Test-B / General Guard)

| Split | Raw Foundation (`deberta-v3-large`) | Wave 5 Adapter | Net Delta | Gate |
|---|---:|---:|---:|---|
| **Blind Test-A** (`n=400`) | 52.25% (209/400) | **94.25%** (377/400) | **+42.00%** | PASS (`>=80%`, `>=+5%`, McNemar `p=1.19e-42`) |
| **OOD Test-B** (`n=200`) | 81.50% (163/200) | **91.00%** (182/200) | **+9.50%** | PASS (`delta > 0`) |
| **General Guard** (`n=300`) | 50.33% | **58.33%** | **+8.00%** | PASS (`drop <= 2.0%`) |

- **Exact McNemar Contingency (Test-A)**: `foundation_only_correct=8`, `adapter_only_correct=176`, one-sided exact `p = 1.193e-42`.
- **Determinism (`adapterexec`)**: Live double-run parity verified on `https://t2.sidecoo.com/run/wave5_FACT_CHECK` (`bit_exact_two_run_match=True`, latencies `[61637.7, 4331.7] ms`).

## Scope & Known Limitations
- Optimized strictly for pairwise judgment quality evaluation within `FACT_CHECK` under Telegraph's 512-token DeBERTa-v3-large `lora-v2` interface.
- Inputs significantly longer than 512 tokens are truncated per official runtime rules; domain shifts outside the open benchmark taxonomy may revert toward foundation priors via WiSE-FT regularization.
