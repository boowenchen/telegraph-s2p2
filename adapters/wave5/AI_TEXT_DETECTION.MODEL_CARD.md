# Model Card — Wave 5 `AI_TEXT_DETECTION` Evaluator Adapter (`lora-v2`)

## Overview
- **Intent Family**: `AI_TEXT_DETECTION`
- **Artifact**: `wave5_AI_TEXT_DETECTION.safetensors` (3,162,928 bytes, F32 Telegraph `lora-v2`)
- **Ethereum Keccak-256**: `0x003711ca27f067303da29f265dd38c19d5d7b199465bf6e35d34839df5b2ae56`
- **Live Deterministic Endpoint**: `https://t2.sidecoo.com/run/wave5_AI_TEXT_DETECTION` (Cloudflare Named Tunnel -> official `adapterexec`)
- **Training Recipe**: `LoRA+` (8× B/A learning-rate ratio) + `LP-FT` (frozen-feature classifier warmup) + Bradley-Terry margin loss + KL-to-foundation regularization (`λ_KL=0.1` on 20% general mix) + `WiSE-FT` post-hoc interpolation (`λ=1.0`)
- **Architecture**: Rank `8`, Alpha `16.0`, Targets `attn.query, attn.value`, Best Seed `1024`

## Dataset & Licensing (Zero Track 03 Reuse)
- **Primary Benchmark**: RAID (Dugan et al., ACL 2024 — multi-generator human vs AI detection)
- **License**: `MIT`
- **Split Protocol**: 4 in-domain text domains (Test-A); unseen domains & generators (Test-B OOD)
- **Contamination Separation**: 0 rows shared with Track 03 Eval Pool; all shortcut baselines (length, lexical overlap, bag-of-words) audited prior to training (`track2/wave5_dataset_audit.json`).

## Blind Evaluation Results (One-Shot Test-A / OOD Test-B / General Guard)

| Split | Raw Foundation (`deberta-v3-large`) | Wave 5 Adapter | Net Delta | Gate |
|---|---:|---:|---:|---|
| **Blind Test-A** (`n=200`) | 37.50% (75/200) | **93.50%** (187/200) | **+56.00%** | PASS (`>=80%`, `>=+5%`, McNemar `p=2.21e-28`) |
| **OOD Test-B** (`n=200`) | 37.00% (74/200) | **98.50%** (197/200) | **+61.50%** | PASS (`delta > 0`) |
| **General Guard** (`n=300`) | 50.33% | **65.00%** | **+14.67%** | PASS (`drop <= 2.0%`) |

- **Exact McNemar Contingency (Test-A)**: `foundation_only_correct=6`, `adapter_only_correct=118`, one-sided exact `p = 2.210e-28`.
- **Determinism (`adapterexec`)**: Live double-run parity verified on `https://t2.sidecoo.com/run/wave5_AI_TEXT_DETECTION` (`bit_exact_two_run_match=True`, latencies `[56963.0, 2929.2] ms`).

## Scope & Known Limitations
- Optimized strictly for pairwise judgment quality evaluation within `AI_TEXT_DETECTION` under Telegraph's 512-token DeBERTa-v3-large `lora-v2` interface.
- Inputs significantly longer than 512 tokens are truncated per official runtime rules; domain shifts outside the open benchmark taxonomy may revert toward foundation priors via WiSE-FT regularization.
