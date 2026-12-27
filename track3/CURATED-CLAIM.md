# Track 03 — Evaluation Pool Coverage & Quality Summary (`boowenchen`)

- **Updated**: `2026-12-27T16:45:00Z`
- **Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **Scope**: Non-raw aggregate statistics and `row_hash` inventory only (`curated_claim.json`).

## Live Devnode Summary & Positioning

- **Only Full-Catalog Coverage on Devnode**: **`142 / 142` (100%) canonical intents** covered with live `eligible` / `admitted` rows — **`+51` more covered intents than the #1 volume pool (`91` intents)** and **`+110` more than the #3 pool (`32` intents)**, including 35 keyless `truth_source` YAMLs and 4 newly unlocked `<3`-submitter pools.
- **Volume & Anjoman Parity**: **`4,660` live `eligible` / `admitted` rows** (`#2` by active eligible volume on S2P2), with **`4,660 / 4,660` submitted on Anjoman**.
- **Anti-Shortcut Engineering**: **`4,158` curated primary rows** (Waves 4–11) led by **`2,059` strict anti-shortcut core rows** (`0.00%` `chosen == truth` verbatim rate, 50/50 length-balanced, verified zero overlap against Track 02 adapters).

| Metric | Rows | Intents | Notes |
| --- | ---: | ---: | --- |
| Live `eligible` / `admitted` on devnode | **4,660** | **142 / 142 (100%)** | Verified live via `/api/evalpool/submissions/mine`; `4,660/4,660` submitted on Anjoman |
| **Curated primary set (Waves 4–11)** | **4,158** | **129** | Active eligible rows from length-balanced and anti-shortcut batches (excludes 502 Day-1 legacy rows) |
| **Anti-shortcut core (Waves 7–11)** | **2,059** | **42** | `0.00%` `chosen == truth` verbatim rate + 50/50 length balance |
| Total submitted across all waves | 7,091 | 142 | `eligible`/`admitted`: 4,660 (`65.7%`) · `quarantine`: 1,992 · `rejected`: 429 · `superseded`: 10 |

## Per-Batch Breakdown

| Batch Era (UTC) | `eligible` | `quarantine` | `rejected` | `superseded` | Included in Curated Set | Format Profile |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| Waves 4–6 (`2026-12-21`) | 2,099 | 0 | 0 | 0 | Yes | 50/50 length-balanced factual pairs (`0%` rejection) |
| Waves 7–8 (`2026-12-22`) | 1,990 | 1,855 | 397 | 7 | Yes (Core) | Anti-shortcut paraphrase pairs (`0.00%` `chosen == truth`) + 35 keyless `truth_source` YAMLs |
| Waves 9–11 (`2026-12-24`) | 69 | 137 | 29 | 0 | Yes (Core) | Balanced length (`50.0%`), `0.00%` `chosen == truth`, targeted coverage top-up unlocking 142/142 |
| Waves 1–3 (`2026-12-20`) | 502 | 0 | 3 | 3 | Excluded | Early Day-1 batch omitted from curated primary count |

## Intents Pending Eligible Rows (`0`)

- None (`142 / 142` complete)
