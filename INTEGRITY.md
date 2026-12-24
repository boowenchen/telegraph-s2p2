# Anti-Contamination & Data Integrity Audit (`boowenchen`)

> **Updated**: `2026-12-24 UTC`  
> **Submitter Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`  
> **Scope**: Cross-track isolation between Track 02 LoRA-v2 training corpora and Track 03 Evaluation Pool submissions, whole-corpus shortcut neutralization, fail-closed adapter gating, and credential hygiene.

---

## 1. Strict Track 02 / Track 03 Separation

Telegraph Protocol Season II Part 2 assigns 20% judging weight to Integrity & Anti-Manipulation. Our Track 02 and Track 03 pipelines maintain strict isolation:

| Audit Dimension | Measured Result | Gate | Status |
| --- | --- | --- | --- |
| Track 02 Waves 1–4 training/val vs Track 03 local prompts | `11,480 × 2,605` checked: **`0` exact**, **`0` near-duplicate** (`max Jaccard 0.4000`) | `== 0`, `< 0.70` | **PASS** |
| Track 02 **Wave 5 Public-Benchmark Series** (`#1940, #1955, #1958, #1966, #1972, #1973, #1978`) | Trained, validated, and gated **100% on open-licensed public academic benchmarks** (`BLiMP`, `VitaminC`, `RAID`, `AG News/DBpedia-14`, `Phishing URL`, `Enron/UCI SMS`, `FinQA`, `UltraFeedback/HH-RLHF`, `HumanEvalPack`) — **`0` Track 03 rows touched at any stage** (`track2/wave5_dataset_audit.json`, `track2/wave5b_dataset_audit.json`) | `== 0` | **PASS** |
| Wave 5 Fail-Closed Blind Gate Governance | 7/10 families passed all 5 blind gates (`Test-A >= 80%`, `delta >= +5%`, `McNemar p < 0.05`, `Test-B > 0`, `Guard drop <= 2%`) and shipped; 3/10 (`FINANCIAL_DATA` `71.75%`, `CHAT_COMPLETION` `61.34%`, `CODE_GENERATION` `51.61%`) held back honestly without moving thresholds | Frozen pre-eval | **PASS** |
| Track 02 **Stage 2B Gentle PEFT Series** (`#2082–#2090`) | 11 symmetric factual-truth datasets audited against all `7,039` Track 03 prompts (**`0` overlap**), 11/11 passing official `--check-data`; 9/9 `NO_CHAMP` & soft-champion targets matched foundation (`40/40` vs `40/40`, small margin delta `+0.002`–`+0.02`, 0 flipped pairs on clean validation); 2 rival challengers (`CONTRACT_OBLIGATION_AUDIT`, `DELIVERY_WINDOW_VERIFY`) held back after margin comparison vs `#1798`/`#1709` | `== 0`, honest disclosure | **PASS** |
| Track 02 Honest Rejections & Withdrawals | **`#1940 GRAMMAR_SPELL_CHECK`** was rejected `0/15` on live devnode (BLiMP task-format inversion) and withdrawn from Anjoman. **`#1978 FRAUD_DETECTION`** scored `1/10` on an independent 70-pair natural-format audit (instruction-style `truth`) and was proactively withdrawn from Anjoman prior to evaluation. | Transparent disclosure | **PASS** |
| Live On-Chain Champion Validation | `#1825 IMAGE_CAPTIONING` promoted on live devnode head-to-head evaluation (`22/27 = 81.48%`, dethroning incumbent). Original Dec 21 quick-tunnel URL has expired; identical bit-exact artifact is permanently hosted at `https://t2.sidecoo.com/run/IMAGE_CAPTIONING`. | Live devnode | **PASS** |

*Historical note*: An earlier Wave 4 local screening script (`track2/train_wave4_sniper_pk.sh`) ran offline comparative checks against local `private-evalpool` slices for model selection while never training on Track 03 rows. In Wave 5 (`2026-12-22`), all Track 02 development, validation, and release gating migrated exclusively to open-licensed public human-annotated benchmarks (`track2/WAVE5-REPORT.md`), achieving complete end-to-end separation.

---

## 2. Track 03 Self-Audited Curated Claim & Shortcut Transparency (`7,048` Submitted / `4,649` Live `eligible` / `4,147` Claimed)

Automated whole-corpus audit ([`track3/shortcut_audit.json`](track3/shortcut_audit.json)) and self-audited claim ([`track3/CURATED-CLAIM.md`](track3/CURATED-CLAIM.md), aggregate statistics and `row_hash` IDs only — zero raw text exported):

| Quality Metric | Measured Value | Notes |
| --- | --- | --- |
| Live devnode readback (`2026-12-24 UTC`) | **`4,649` `eligible`** across **`137` intents** (`1,975` quarantine, `414` rejected, `10` superseded) | `5` submitted intents currently have `0` eligible rows (`CLOUD_RESOURCE_USAGE_GENERAL`, `ENTITY_EXTRACTION_GENERAL`, `FX_NOW_EUR`, `PORT_SCAN_AUDIT_GENERAL`, `THREAT_INTELLIGENCE_INDICATOR`) and are not claimed. Wave 9 (`192` rows) has `58` eligible, `120` quarantine, and **`14` rejected**. |
| **Self-Audited Primary Claim** | **`4,147` verified `eligible` rows** (`2,048` strict anti-shortcut core in Waves 7–9) | Proactively excludes `502` legacy Day-1 Waves 1–3 rows (early verbosity skew `72.7–99.2%`) plus all non-eligible rows. |
| **`ref-overlap` shortcut distribution** | Pooled **`~45.2%`** (bimodal by wave) | Reflects two distinct regimes rather than uniform neutralization: Waves 1–6 (`80.5–98.3%` direct factual overlap) vs Waves 7–8 Goldilocks (`4.4–17.4%` anti-shortcut paraphrase) plus balanced Wave 9 (`~42.2%`). |
| **`chosen == truth` verbatim rate** | **`0.50%`** (`0.00%` across all Wave 7–9 rows) | Eliminates exact-string truth leakage in modern batches |
| Forbidden `source_kind` (`llm`, `synthetic`, `generated`, `model`) | **`0`** | Enforced offline prior to EIP-191 signing |
| Raw eval-pool prompts/answers published in public repo | **`0`** | Only non-raw `row_hash`, `intent_id`, `status`, and aggregate provenance domains published |

---

## 3. Track 02 Determinism & Foundation Compliance

- **Pinned Foundation**: Every adapter targets `minicheck-deberta-v3-large-512-with-ref-v1` (SHA-256 `ec915083f2861de46875bfafee1a9c93070d81d71a91cb22689a4adb4705b726`). Base model weights are **never** redistributed in this repository.
- **Bit-Exact Verification**: Every registered `.safetensors` artifact passed double-run bit-exact scoring via official `adapterexec` (`adapters/*.verify.json`, `adapters/wave5/*.verify.json`) and matches its on-chain Ethereum Keccak-256 hash verified via `/registrations/hash-remote`.
- **Permanent HTTPS Serving**: All Wave 5 adapters run behind permanent Cloudflare Named Tunnel `https://t2.sidecoo.com/run/wave5_<FAMILY>` with bounded validator-safe request/queue limits (`4 MiB`, `256` pairs/batch, chunked keepalive).

---

## 4. Credential & Secret Hygiene

- Zero private keys, mnemonics, JWTs, or Anjoman/provider API keys exist in git history or working tree.
- All 4 UTC days of MCP wallet-escrow transcripts under `mcp-evidence/` (`2026-12-20`, `2026-12-21`, `2026-12-22`, `2026-12-24 UTC`) are scrubbed of bearer/API key prefixes (`anjoman_<REDACTED>`) and pass `verify.py --judge` secret-leak checks (`CLEAN`).
