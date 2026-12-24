# Track 03 — Evaluation Pool Coverage & Quality Summary (`boowenchen`)

- **Updated**: `2026-12-24T16:20:54Z`
- **Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **Scope**: Non-raw aggregate statistics and `row_hash` inventory only (`curated_claim.json`).

## Live Devnode Summary

| Metric | Rows | Intents | Notes |
| --- | ---: | ---: | --- |
| Live `eligible` on devnode | **4,658** | **141** | Verified live via `/api/evalpool/submissions/mine` |
| **Curated primary set (Waves 4–10)** | **4,156** | **128** | Active eligible rows from length-balanced and anti-shortcut batches (excludes 502 Day-1 legacy rows) |
| **Anti-shortcut core (Waves 7–10)** | **2,057** | **41** | `0.00%` `chosen == truth` verbatim rate |
| Total submitted across all waves | 7,088 | 142 | `quarantine`: 1,992 · `rejected`: 428 · `superseded`: 10 |

## Per-Batch Breakdown

| Batch Era (UTC) | `eligible` | `quarantine` | `rejected` | `superseded` | Included in Curated Set | Format Profile |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| Waves 4–6 (`2026-12-21`) | 2,099 | 0 | 0 | 0 | Yes | 50/50 length-balanced factual pairs (`0%` rejection) |
| Waves 7–8 (`2026-12-22`) | 1,990 | 1,855 | 397 | 7 | Yes (Core) | Anti-shortcut paraphrase pairs (`0.00%` `chosen == truth`) + 22 keyless `truth_source` YAMLs |
| Waves 9–10 (`2026-12-24`) | 67 | 137 | 28 | 0 | Yes (Core) | Balanced length (`50.0%`), `0.00%` `chosen == truth`, targeted coverage top-up |
| Waves 1–3 (`2026-12-20`) | 502 | 0 | 3 | 3 | Excluded | Early Day-1 batch omitted from curated primary count |

## Intents Pending Eligible Rows (`1`)

- `FX_NOW_EUR`
