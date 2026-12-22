# Track 02 — Wave 5 Public-Benchmark Evaluator Adapter Report (`boowenchen`)

> **Completed**: `2026-12-22 UTC` · **Hardware**: Local NVIDIA RTX 3060 Ti (8 GB VRAM, `897 MB` peak via `bfloat16` base + FP32 LoRA/head + cached-feature LP-FT + gradient checkpointing)  
> **Foundation**: `minicheck-deberta-v3-large-512-with-ref-v1` (pinned SHA-256 `ec915083f2861de46875bfafee1a9c93070d81d71a91cb22689a4adb4705b726`, never redistributed)  
> **Permanent Deterministic Serving Endpoint**: `https://t2.sidecoo.com/run/wave5_<FAMILY>` (Cloudflare Named Tunnel -> official `adapterexec`)

---

## 1. Training Recipe & Fail-Closed Release Protocol

Every Wave 5 adapter was trained with `track2/train_wave5_lora.py` strictly on **open-licensed, human-annotated academic benchmarks** with **zero Track 03 Evaluation Pool rows** in training, validation, or model selection:

1. **LoRA+ (`8×` B/A learning-rate ratio)** on `attn.query, attn.value` (`rank=8, alpha=16.0`) for rapid feature adaptation without over-parameterizing the 512-token backbone.
2. **Two-stage LP-FT**: Stage 1 caches frozen backbone representations and trains the scalar reward head first; Stage 2 jointly fine-tunes LoRA+ adapters and head.
3. **Bradley-Terry + KL-to-Foundation Regularization**: Pairwise preference objective coupled with `λ_KL = 0.1` anchor loss on a 20% general-domain mix to prevent catastrophic forgetting.
4. **Post-hoc `WiSE-FT` Weight-Space Interpolation**: Sweeps `λ ∈ {0.25, 0.50, 0.75, 1.00}` on held-out dev split across 2 seeds (`42, 1024`).
5. **Frozen 5-Part Blind Release Gate** (evaluated once on sealed splits — thresholds never loosened post-hoc):
   - Blind `Test-A` accuracy **`>= 80.0%`**
   - Net gain over raw foundation **`>= +5.0%`**
   - Exact one-sided **McNemar `p < 0.05`**
   - Out-of-distribution `Test-B` net gain **`> 0`**
   - General-domain `Guard` (`n=300`) accuracy drop **`<= 2.0%`**

---

## 2. Full Benchmark Results (All 10 Families — 7 Shipped, 3 Held Back Under Frozen Gate)

| Intent Family | Benchmark (License) | Raw Base Test-A | Wave 5 Test-A | Test-A Delta | Exact McNemar `p` | OOD Test-B (`Δ`) | Guard `n=300` (`Δ`) | 5-Part Gate | Release Action |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| **`GRAMMAR_SPELL_CHECK`** | BLiMP (`CC BY 4.0`) | `35.75%` | **`84.75%`** | **`+49.00%`** | **`1.40e-41`** | `95.50%` (**`+53.00%`**) | `59.00%` (**`+8.67%`**) | **5/5 PASS** | **Shipped `#1940`** ([Card](../adapters/wave5/GRAMMAR_SPELL_CHECK.MODEL_CARD.md)) |
| **`FACT_CHECK`** | VitaminC (`CC BY-SA 3.0`) | `52.25%` | **`94.25%`** | **`+42.00%`** | **`1.19e-42`** | `91.00%` (**`+9.50%`**) | `58.33%` (**`+8.00%`**) | **5/5 PASS** | **Shipped `#1955`** ([Card](../adapters/wave5/FACT_CHECK.MODEL_CARD.md)) |
| **`CONTENT_VERIFICATION`** | VitaminC (`CC BY-SA 3.0`) | `79.25%` | **`96.50%`** | **`+17.25%`** | **`9.46e-18`** | `54.00%` (**`+0.50%`**) | `66.00%` (**`+15.67%`**) | **5/5 PASS** | **Shipped `#1958`** ([Card](../adapters/wave5/CONTENT_VERIFICATION.MODEL_CARD.md)) |
| **`AI_TEXT_DETECTION`** | RAID (`MIT`, ACL 2024) | `37.50%` | **`93.50%`** | **`+56.00%`** | **`2.21e-28`** | `98.50%` (**`+61.50%`**) | `65.00%` (**`+14.67%`**) | **5/5 PASS** | **Shipped `#1966`** ([Card](../adapters/wave5/AI_TEXT_DETECTION.MODEL_CARD.md)) |
| **`TEXT_CLASSIFICATION`** | AG News + DBpedia-14 OOD (`CC BY-SA 3.0`) | `66.50%` | **`96.25%`** | **`+29.75%`** | **`2.41e-30`** | `96.50%` (**`+9.00%`**) | `63.67%` (**`+13.33%`**) | **5/5 PASS** | **Shipped `#1972`** ([Card](../adapters/wave5/TEXT_CLASSIFICATION.MODEL_CARD.md)) |
| **`URL_SCAN`** | Phishing URL (`CC BY 4.0`) + ODbL OOD | `47.00%` | **`94.00%`** | **`+47.00%`** | **`2.02e-45`** | `83.00%` (**`+35.50%`**) | `57.33%` (**`+7.00%`**) | **5/5 PASS** | **Shipped `#1973`** ([Card](../adapters/wave5/URL_SCAN.MODEL_CARD.md)) |
| **`FRAUD_DETECTION`** | Enron Email + UCI SMS OOD (`CC BY 4.0`) | `44.75%` | **`95.25%`** | **`+50.50%`** | **`1.02e-50`** | `62.00%` (**`+11.00%`**) | `56.67%` (**`+6.33%`**) | **5/5 PASS** | **Shipped `#1978`** ([Card](../adapters/wave5/FRAUD_DETECTION.MODEL_CARD.md)) |
| `FINANCIAL_DATA` | FinQA (`CC BY 4.0`) | `50.75%` | `71.75%` | `+21.00%` | `5.74e-10` | `73.50%` (`+24.50%`) | `63.67%` (`+13.33%`) | 4/5 (`<80%` abs) | **Held back** (raw log in `wave5_reports/`) |
| `CHAT_COMPLETION` | UltraFeedback (`MIT`) + HH-RLHF (`MIT` OOD) | `54.64%` | `61.34%` | `+6.70%` | `6.50e-02` | `53.00%` (`+5.00%`) | `57.33%` (`+7.00%`) | 3/5 (`<80%`, `p>0.05`) | **Held back** (raw log in `wave5_reports/`) |
| `CODE_GENERATION` | HumanEvalPack (`MIT`) | `55.81%` | `51.61%` | `-4.19%` | `9.50e-01` | `50.61%` (`+1.83%`) | `55.00%` (`+4.67%`) | 2/5 FAIL | **Held back** (raw log in `wave5_reports/`) |

---

## 3. Key Findings & Takeaways

1. **Zero Catastrophic Forgetting Across All 10 Runs**: KL-to-foundation regularization + LP-FT not only prevented regression on the 300-pair General Guard split — all 10 adapters exhibited **positive transfer (`+4.67%` to `+15.67%`)** over raw foundation (`50.33%`).
2. **Strong Out-of-Distribution Generalization**: Across unseen BLiMP paradigms (`95.50%`, `+53.00%`), unseen RAID domains/generators (`98.50%`, `+61.50%`), unseen 14-class DBpedia-14 ontology (`96.50%`, `+9.00%`), independent phishing URL corpora (`83.00%`, `+35.50%`), and cross-medium Email -> SMS fraud transfer (`62.00%`, `+11.00%`), Wave 5 adapters transferred cleanly without relying on lexical or length shortcuts (`track2/wave5_dataset_audit.json`, `track2/wave5b_dataset_audit.json`).
3. **Disciplined Fail-Closed Governance**: `FINANCIAL_DATA` (`+21.00%`, `p = 5.74e-10`), `CHAT_COMPLETION` (`+6.70%` on length-neutralized UltraFeedback, `+5.00%` OOD HH-RLHF), and `CODE_GENERATION` (`-4.19%`) were cleanly held back rather than loosening the pre-committed `>= 80%` & `p < 0.05` release gate, with complete JSON logs preserved in [`wave5_reports/`](wave5_reports/) for transparent peer inspection.
4. **Live Determinism**: All 7 shipped Wave 5 adapters (`#1940`, `#1955`, `#1958`, `#1966`, `#1972`, `#1973`, `#1978`) passed double-run bit-exact verification via `https://t2.sidecoo.com/run/wave5_<FAMILY>` (`2.9–5.3s` warm batch latency) and exact Ethereum Keccak-256 verification via official `/registrations/hash-remote`.
