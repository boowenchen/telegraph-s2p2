# Model Card — Wave 5 `TEXT_CLASSIFICATION` Evaluator Adapter (`lora-v2`)

## Overview
- **Intent Family**: `TEXT_CLASSIFICATION`
- **Artifact**: `wave5_TEXT_CLASSIFICATION.safetensors` (3,162,928 bytes, F32 Telegraph `lora-v2`)
- **Ethereum Keccak-256**: `0xf0c9993a23f62ca6510ed7ad6c2f133d3d4bd98158eab70e04f810392c35f187`
- **Live Deterministic Endpoint**: `https://t2.sidecoo.com/run/wave5_TEXT_CLASSIFICATION` (Cloudflare Named Tunnel -> official `adapterexec`)
- **Training Recipe**: `LoRA+` (8× B/A learning-rate ratio) + `LP-FT` (frozen-feature classifier warmup) + Bradley-Terry margin loss + KL-to-foundation regularization (`λ_KL=0.1` on 20% general mix) + `WiSE-FT` post-hoc interpolation (`λ=1.0`)
- **Architecture**: Rank `8`, Alpha `16.0`, Targets `attn.query, attn.value`, Best Seed `1024`

## Dataset & Licensing (Zero Track 03 Reuse)
- **Primary Benchmark**: AG News (Zhang et al., NeurIPS 2015) + DBpedia-14 OOD (CC BY-SA 3.0)
- **License**: `CC BY-SA 3.0 / Academic`
- **Split Protocol**: 4-class news topic classification (Test-A); 14 unseen Wikipedia ontology classes (Test-B OOD)
- **Contamination Separation**: 0 rows shared with Track 03 Eval Pool; all shortcut baselines (length, lexical overlap, bag-of-words) audited prior to training (`track2/wave5_dataset_audit.json`).

## Blind Evaluation Results (One-Shot Test-A / OOD Test-B / General Guard)

| Split | Raw Foundation (`deberta-v3-large`) | Wave 5 Adapter | Net Delta | Gate |
|---|---:|---:|---:|---|
| **Blind Test-A** (`n=400`) | 66.50% (266/400) | **96.25%** (385/400) | **+29.75%** | PASS (`>=80%`, `>=+5%`, McNemar `p=2.41e-30`) |
| **OOD Test-B** (`n=200`) | 87.50% (175/200) | **96.50%** (193/200) | **+9.00%** | PASS (`delta > 0`) |
| **General Guard** (`n=300`) | 50.33% | **63.67%** | **+13.33%** | PASS (`drop <= 2.0%`) |

- **Exact McNemar Contingency (Test-A)**: `foundation_only_correct=6`, `adapter_only_correct=125`, one-sided exact `p = 2.410e-30`.
- **Determinism (`adapterexec`)**: Live double-run parity verified on `https://t2.sidecoo.com/run/wave5_TEXT_CLASSIFICATION` (`bit_exact_two_run_match=True`, latencies `[103666.5, 4128.3] ms`).

## Scope & Known Limitations
- Optimized strictly for pairwise judgment quality evaluation within `TEXT_CLASSIFICATION` under Telegraph's 512-token DeBERTa-v3-large `lora-v2` interface.
- Inputs significantly longer than 512 tokens are truncated per official runtime rules; domain shifts outside the open benchmark taxonomy may revert toward foundation priors via WiSE-FT regularization.
