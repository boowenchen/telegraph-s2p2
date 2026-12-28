# Track 03 — Evaluation Pool Coverage & Quality Summary (`boowenchen`)

- **Updated**: `2026-12-28T04:43:30Z`
- **Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **Scope**: Non-raw aggregate statistics and `row_hash` inventory only (`curated_claim.json`).

## Live Devnode Summary

| Metric | Rows | Intents | Notes |
| --- | ---: | ---: | --- |
| Live `eligible` + `admitted` on devnode | **4,805** | **142** | Verified live via `/api/evalpool/submissions/mine` (4,723 eligible + 82 admitted) |
| **Curated primary set (Waves 4–11)** | **4,303** | **129** | Active eligible/admitted rows from length-balanced and anti-shortcut batches (excludes 502 Day-1 legacy rows) |
| **Anti-shortcut core (Waves 7–11)** | **2,204** | **48** | `0.00%` `chosen == truth` verbatim rate |
| Total submitted across all waves | 7,473 | 142 | `quarantine`: 2,223 · `rejected`: 435 · `superseded`: 10 |

## Per-Batch Breakdown

| Batch Era (UTC) | `eligible+admitted` | `quarantine` | `rejected` | `superseded` | Included in Curated Set | Format Profile |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| Waves 4–6 (`2026-12-21`) | 2,099 | 0 | 0 | 0 | Yes | 50/50 length-balanced factual pairs (`0%` rejection) |
| Waves 7–8 (`2026-12-22`) | 1,990 | 1,855 | 397 | 7 | Yes (Core) | Anti-shortcut paraphrase pairs (`0.00%` `chosen == truth`) + 22 keyless `truth_source` YAMLs |
| Waves 9–10 (`2026-12-24`) | 69 | 137 | 29 | 0 | Yes (Core) | Balanced length (`50.0%`), `0.00%` `chosen == truth`, targeted coverage top-up |
| Wave 11 (`2026-12-28`, Goldilocks v5) | 145 | 231 | 6 | 0 | Yes (Core) | Strict `25/25` class balance, `material_check`-complete hard reasoning pairs (`0.00%` `chosen == truth`) |
| Waves 1–3 (`2026-12-20`) | 502 | 0 | 3 | 3 | Excluded | Early Day-1 batch omitted from curated primary count |

## Intents Pending Eligible Rows (`0`)

- None
