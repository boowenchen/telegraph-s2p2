# Model Card — Wave 5 `URL_SCAN` Evaluator Adapter (`lora-v2`)

## Overview
- **Intent Family**: `URL_SCAN`
- **Artifact**: `wave5_URL_SCAN.safetensors` (3,162,920 bytes, F32 Telegraph `lora-v2`)
- **Ethereum Keccak-256**: `0x15415dc781d5107189702a287cfefff6508fd07a9f161fbdf22dff558240346a`
- **Live Deterministic Endpoint**: `https://t2.sidecoo.com/run/wave5_URL_SCAN` (Cloudflare Named Tunnel -> official `adapterexec`)
- **Training Recipe**: `LoRA+` (8× B/A learning-rate ratio) + `LP-FT` (frozen-feature classifier warmup) + Bradley-Terry margin loss + KL-to-foundation regularization (`λ_KL=0.1` on 20% general mix) + `WiSE-FT` post-hoc interpolation (`λ=1.0`)
- **Architecture**: Rank `8`, Alpha `16.0`, Targets `attn.query, attn.value`, Best Seed `42`

## Dataset & Licensing (Zero Track 03 Reuse)
- **Primary Benchmark**: Phishing URL Benchmark (pirocheto/phishing-url, CC BY 4.0) + shawhin ODbL OOD
- **License**: `CC BY 4.0 / ODbL`
- **Split Protocol**: Host-disjoint phishing vs benign URLs (Test-A); independent phishing URL corpus (Test-B OOD)
- **Contamination Separation**: 0 rows shared with Track 03 Eval Pool; all shortcut baselines (length, lexical overlap, bag-of-words) audited prior to training (`track2/wave5_dataset_audit.json`).

## Blind Evaluation Results (One-Shot Test-A / OOD Test-B / General Guard)

| Split | Raw Foundation (`deberta-v3-large`) | Wave 5 Adapter | Net Delta | Gate |
|---|---:|---:|---:|---|
| **Blind Test-A** (`n=400`) | 47.00% (188/400) | **94.00%** (376/400) | **+47.00%** | PASS (`>=80%`, `>=+5%`, McNemar `p=2.02e-45`) |
| **OOD Test-B** (`n=200`) | 47.50% (95/200) | **83.00%** (166/200) | **+35.50%** | PASS (`delta > 0`) |
| **General Guard** (`n=300`) | 50.33% | **57.33%** | **+7.00%** | PASS (`drop <= 2.0%`) |

- **Exact McNemar Contingency (Test-A)**: `foundation_only_correct=12`, `adapter_only_correct=200`, one-sided exact `p = 2.024e-45`.
- **Determinism (`adapterexec`)**: Live double-run parity verified on `https://t2.sidecoo.com/run/wave5_URL_SCAN` (`bit_exact_two_run_match=True`, latencies `[71852.3, 4179.5] ms`).

## Scope & Known Limitations
- Optimized strictly for pairwise judgment quality evaluation within `URL_SCAN` under Telegraph's 512-token DeBERTa-v3-large `lora-v2` interface.
- Inputs significantly longer than 512 tokens are truncated per official runtime rules; domain shifts outside the open benchmark taxonomy may revert toward foundation priors via WiSE-FT regularization.
