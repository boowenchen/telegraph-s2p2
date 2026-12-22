# Model Card — Wave 5 `CONTENT_VERIFICATION` Evaluator Adapter (`lora-v2`)

## Overview
- **Intent Family**: `CONTENT_VERIFICATION`
- **Artifact**: `wave5_CONTENT_VERIFICATION.safetensors` (3,162,928 bytes, F32 Telegraph `lora-v2`)
- **Ethereum Keccak-256**: `0xdc2965b2fc3be72e21c12565006f882996d77fbfed60372609149eab6527afee`
- **Live Deterministic Endpoint**: `https://t2.sidecoo.com/run/wave5_CONTENT_VERIFICATION` (Cloudflare Named Tunnel -> official `adapterexec`)
- **Training Recipe**: `LoRA+` (8× B/A learning-rate ratio) + `LP-FT` (frozen-feature classifier warmup) + Bradley-Terry margin loss + KL-to-foundation regularization (`λ_KL=0.1` on 20% general mix) + `WiSE-FT` post-hoc interpolation (`λ=1.0`)
- **Architecture**: Rank `8`, Alpha `16.0`, Targets `attn.query, attn.value`, Best Seed `1024`

## Dataset & Licensing (Zero Track 03 Reuse)
- **Primary Benchmark**: VitaminC (Schuster et al., NAACL 2021 — evidence-grounded entailment)
- **License**: `CC BY-SA 3.0`
- **Split Protocol**: Balanced lexical-overlap evidence verification pairs; zero overlap shortcut (50.0% baseline)
- **Contamination Separation**: 0 rows shared with Track 03 Eval Pool; all shortcut baselines (length, lexical overlap, bag-of-words) audited prior to training (`track2/wave5_dataset_audit.json`).

## Blind Evaluation Results (One-Shot Test-A / OOD Test-B / General Guard)

| Split | Raw Foundation (`deberta-v3-large`) | Wave 5 Adapter | Net Delta | Gate |
|---|---:|---:|---:|---|
| **Blind Test-A** (`n=400`) | 79.25% (317/400) | **96.50%** (386/400) | **+17.25%** | PASS (`>=80%`, `>=+5%`, McNemar `p=9.46e-18`) |
| **OOD Test-B** (`n=200`) | 53.50% (107/200) | **54.00%** (108/200) | **+0.50%** | PASS (`delta > 0`) |
| **General Guard** (`n=300`) | 50.33% | **66.00%** | **+15.67%** | PASS (`drop <= 2.0%`) |

- **Exact McNemar Contingency (Test-A)**: `foundation_only_correct=4`, `adapter_only_correct=73`, one-sided exact `p = 9.459e-18`.
- **Determinism (`adapterexec`)**: Live double-run parity verified on `https://t2.sidecoo.com/run/wave5_CONTENT_VERIFICATION` (`bit_exact_two_run_match=True`, latencies `[72162.3, 5328.8] ms`).

## Scope & Known Limitations
- Optimized strictly for pairwise judgment quality evaluation within `CONTENT_VERIFICATION` under Telegraph's 512-token DeBERTa-v3-large `lora-v2` interface.
- Inputs significantly longer than 512 tokens are truncated per official runtime rules; domain shifts outside the open benchmark taxonomy may revert toward foundation priors via WiSE-FT regularization.
