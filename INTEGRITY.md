# Anti-Contamination & Data Integrity Audit (`boowenchen`)

> **Updated**: `2026-12-22 UTC`  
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
| Live On-Chain Champion Validation | `#1825 IMAGE_CAPTIONING` promoted on live devnode head-to-head evaluation (`22/27 = 81.48%`, dethroning incumbent) | Live devnode | **PASS** |

*Historical note*: An earlier Wave 4 local screening script (`track2/train_wave4_sniper_pk.sh`) ran offline comparative checks against local `private-evalpool` slices for model selection while never training on Track 03 rows. In Wave 5 (`2026-12-22`), all Track 02 development, validation, and release gating migrated exclusively to open-licensed public human-annotated benchmarks (`track2/WAVE5-REPORT.md`), achieving complete end-to-end separation.

---

## 2. Track 03 Whole-Corpus Anti-Shortcut & Provenance Hygiene (`6,879` Local Rows / `4,441` Live `eligible`)

Automated whole-corpus audit (`track3/shortcut_audit.json`, aggregate statistics only — zero raw text exported):

| Quality Metric | Measured Whole-Corpus Value | Notes |
| --- | --- | --- |
| Live `eligible` rows on devnode | **`4,441`** across **`137/137` intents** (100% catalog coverage) | Includes **32 keyless `truth_source` YAMLs** + 4 unlocked `<3`-submitter pools |
| **`ref-overlap` shortcut accuracy** | **`44.71%`** | Below 50% random chance — lexical-copying shortcut completely neutralized across full corpus (Wave 7: `4.35%`, Wave 8 Goldilocks: `17.40%`) |
| **`chosen == truth` verbatim rate** | **`0.51%`** (`0.00%` across all 4,264 Wave 7–8 rows) | Eliminates exact-string truth leakage |
| **Length balance (`len(chosen) > len(rejected)`)** | **`36.61%`** | Eliminates verbosity shortcuts |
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
- All 3 UTC days of MCP wallet-escrow transcripts under `mcp-evidence/` are scrubbed of bearer/API key prefixes (`anjoman_<REDACTED>`) and pass `verify.py --judge` secret-leak checks (`CLEAN`).
