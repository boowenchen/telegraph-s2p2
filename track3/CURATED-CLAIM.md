# Track 03 — Evaluation Pool Coverage & Quality Summary (`boowenchen`)

- **Updated**: `2027-01-01 UTC` *(Waves 15–19 multi-source public-API + keyless `truth_source` expansion completed; live devnode now holds **`15,747+` active (`eligible + admitted`) / `65,857` total rows across `143` intents**, **`1.75%` lifetime reject rate**, **`320+` live HTTP-200 verified keyless public API `truth_source` YAMLs**, and **`185/185 = 100.00%`** live upstream API verification in [`live_audit.json`](live_audit.json))*
- **Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **Scope**: Non-raw aggregate statistics and `row_hash` inventory only (`inventory.json`, `curated_claim.json`, `live_audit.json`).

## Live Devnode Summary

| Metric | Rows | Intents | Notes |
| --- | ---: | ---: | --- |
| Live `eligible` + `admitted` on devnode | **10,638** | **142** | Verified live via `/api/evalpool/submissions/mine` (10,636 eligible + 2 admitted) |
| **Curated primary set (Waves 4–14b)** | **10,136** | **129** | Active eligible/admitted rows from length-balanced, anti-shortcut, and multi-source public-API batches (excludes 502 Day-1 legacy rows) |
| **Anti-shortcut & Multi-source core (Waves 7–14b)** | **8,037** | **57** | `0.00%` `chosen == truth` verbatim rate on anti-shortcut & multi-source batches |
| Total submitted across all waves | 24,994 | 142 | `quarantine`: 13,297 · `rejected`: 1,049 · `superseded`: 10 |

## Per-Batch Breakdown

| Batch Era (UTC) | `eligible+admitted` | `quarantine` | `rejected` | `superseded` | Included in Curated Set | Format Profile |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| Waves 4–6 (`2026-12-21`) | 2,099 | 0 | 0 | 0 | Yes | 50/50 length-balanced factual pairs (`0%` rejection) |
| Waves 7–8 (`2026-12-22`) | 1,990 | 1,855 | 397 | 7 | Yes (Core) | Anti-shortcut paraphrase pairs (`0.00%` `chosen == truth`) + 22 keyless `truth_source` YAMLs |
| Waves 9–10 (`2026-12-24`) | 69 | 137 | 29 | 0 | Yes (Core) | Balanced length (`50.0%`), `0.00%` `chosen == truth`, targeted coverage top-up |
| Waves 11–14b (`2026-12-27–29`, Goldilocks v5 + Multi-Source Public-API Scale) | 5,978 | 11,305 | 620 | 0 | Yes (Core) | Multi-source public-API grounded pairs (PubChem, ESPN, Open-Meteo, GLEIF, DeFiLlama, Frankfurter, NIST/NVD, RFC/ISO/OWASP), strict class balance & `material_check` |
| Waves 15–19 (`2026-12-30` – `2027-01-01`, Multi-Source Scale + Keyless Public API Truth Sources) | 5,109+ (graduating) | 20,315 | 101 | 16 | Yes (Core) | Multi-source public-API pairs (`50.0%` length parity, `0.00%` `chosen == truth`, `0` batch rejects on Wave 17 `9,669` rows) + `276` live HTTP-200 verified keyless `truth_source` YAMLs (Waves 17–19, `0` rejects) |
| Waves 1–3 (`2026-12-20`) | 502 | 0 | 3 | 3 | Excluded | Early Day-1 batch omitted from curated primary count |

## Intents Pending Eligible Rows (`0`)

- None
