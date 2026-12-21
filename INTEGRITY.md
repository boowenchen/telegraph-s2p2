# Anti-Contamination & Data Integrity Audit (`boowenchen`)

> **Audited at**: `2026-12-21T19:44:31Z`  
> **Submitter Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`  
> **Scope**: Cross-track isolation between Track 02 LoRA-v2 training corpora (`track2-data/`) and Track 03 Evaluation Pool submissions (`private-evalpool/`), plus public-repo hygiene audit.

---

## 1. Zero-Overlap Proof (Track 02 Training vs. Track 03 Eval Pool)

Telegraph Protocol Season II Part 2 explicitly penalizes self-dealing or eval-pool contamination (20% judging weight on Integrity & Anti-Manipulation). Every Track 02 evaluator adapter was trained strictly on locally generated synthetic/rule-derived contrast corpora, completely isolated from all rows uploaded to the live Track 03 Evaluation Pool.

| Metric | Measured Value | Gate | Status |
| --- | --- | --- | --- |
| Track 02 training/val prompts audited | `12,480` across `19` files | Full corpus | PASS |
| Track 03 local eval-pool prompts audited (Waves 1–4) | `2,605` across `155` files | Full corpus | PASS |
| **Exact normalized prompt matches** | **`0`** (`0.000%`) | `== 0` | **PASS** |
| **Near-duplicate matches (`Jaccard >= 0.70`)** | **`0`** (`0.000%`) | `== 0` | **PASS** |
| **Maximum cross-track token Jaccard similarity** | **`0.4000`** | `< 0.70` | **PASS** |

---

## 2. Anti-Shortcut & Provenance Hygiene (Track 03 Eval Pool)

| Quality Dimension | Measured Value | Details |
| --- | --- | --- |
| Wave 4 length balance (`len(chosen) > len(rejected)`) | **`432/864` (`50.0%`)** | Exact 50/50 split (`9/18` per intent across all 48 Wave 4 intents) eliminating verbosity shortcuts |
| Full corpus (Waves 1–4) preference pairs audited | `2,605` (`chosen>rejected`: `1501`, `rejected>chosen`: `1070`, equal: `34`) | Every pair carries non-empty `truth` + authoritative public `http(s)` `provenance.source_url` |
| Forbidden `source_kind` (`llm`, `synthetic`, `generated`, `model`) | **`0`** | Enforced offline in `evalpool_uploader.py` prior to signing |
| Raw eval-pool prompts/answers published in public repo | **`0`** | Only non-raw `row_hash` / `intent_id` / `status` metadata exists in `track3/inventory.json` |

---

## 3. Track 02 Adapter Integrity & Foundation Compliance

- **Pinned Foundation**: Every adapter targets `minicheck-deberta-v3-large-512-with-ref-v1` (SHA-256 `ec915083f2861de46875bfafee1a9c93070d81d71a91cb22689a4adb4705b726`). Base weights are **never** redistributed in this repository.
- **Anti-Shortcut Data Gate**: All training datasets passed official `python -m float_runtime.train_adapter --check-data` (`0%` train/val leakage, `50/50` length symmetry, `35–55%` BoW surface probe).
- **Bit-Exact Verification**: Every registered `.safetensors` artifact passed double-run bit-exact scoring via official `adapterexec` and matches its on-chain Ethereum Keccak-256 hash (`adapters/*.verify.json`).

---

## 4. Credential & Secret Hygiene

- Zero private keys, mnemonics, JWTs, or Anjoman/provider API keys exist in git history or working tree.
- All MCP session transcripts under `mcp-evidence/` are scrubbed of bearer/API key prefixes (`anjoman_<REDACTED>`).
