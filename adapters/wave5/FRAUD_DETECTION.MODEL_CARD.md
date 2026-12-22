# Model Card — Wave 5 `FRAUD_DETECTION` Evaluator Adapter (`lora-v2`)

## Overview
- **Intent Family**: `FRAUD_DETECTION`
- **Artifact**: `wave5_FRAUD_DETECTION.safetensors` (3,162,928 bytes, F32 Telegraph `lora-v2`)
- **Ethereum Keccak-256**: `0xdffd69a87c9fd332661e65e45d5d70009d93aade1d92affb664be443594e0936`
- **Live Deterministic Endpoint**: `https://t2.sidecoo.com/run/wave5_FRAUD_DETECTION` (Cloudflare Named Tunnel -> official `adapterexec`)
- **Training Recipe**: `LoRA+` (8× B/A learning-rate ratio) + `LP-FT` (frozen-feature classifier warmup) + Bradley-Terry margin loss + KL-to-foundation regularization (`λ_KL=0.1` on 20% general mix) + `WiSE-FT` post-hoc interpolation (`λ=1.0`)
- **Architecture**: Rank `8`, Alpha `16.0`, Targets `attn.query, attn.value`, Best Seed `1024`

## Dataset & Licensing (Zero Track 03 Reuse)
- **Primary Benchmark**: Enron Spam/Fraud Email Corpus + UCI SMS Spam Collection (CC BY 4.0 OOD)
- **License**: `Public Research / CC BY 4.0`
- **Split Protocol**: Corporate email scam/spam vs legitimate (Test-A); cross-medium SMS scam transfer (Test-B OOD)
- **Contamination Separation**: 0 rows shared with Track 03 Eval Pool; all shortcut baselines (length, lexical overlap, bag-of-words) audited prior to training (`track2/wave5_dataset_audit.json`).

## Blind Evaluation Results (One-Shot Test-A / OOD Test-B / General Guard)

| Split | Raw Foundation (`deberta-v3-large`) | Wave 5 Adapter | Net Delta | Gate |
|---|---:|---:|---:|---|
| **Blind Test-A** (`n=400`) | 44.75% (179/400) | **95.25%** (381/400) | **+50.50%** | PASS (`>=80%`, `>=+5%`, McNemar `p=1.02e-50`) |
| **OOD Test-B** (`n=200`) | 51.00% (102/200) | **62.00%** (124/200) | **+11.00%** | PASS (`delta > 0`) |
| **General Guard** (`n=300`) | 50.33% | **56.67%** | **+6.33%** | PASS (`drop <= 2.0%`) |

- **Exact McNemar Contingency (Test-A)**: `foundation_only_correct=10`, `adapter_only_correct=212`, one-sided exact `p = 1.015e-50`.
- **Determinism (`adapterexec`)**: Live double-run parity verified on `https://t2.sidecoo.com/run/wave5_FRAUD_DETECTION` (`bit_exact_two_run_match=True`, latencies `[69065.2, 5038.0] ms`).

## Scope & Known Limitations
- Optimized strictly for pairwise judgment quality evaluation within `FRAUD_DETECTION` under Telegraph's 512-token DeBERTa-v3-large `lora-v2` interface.
- Inputs significantly longer than 512 tokens are truncated per official runtime rules; domain shifts outside the open benchmark taxonomy may revert toward foundation priors via WiSE-FT regularization.
