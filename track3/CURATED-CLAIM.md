# Track 03 — Self-Audited Curated Claim Statement (`boowenchen`)

> **Generated**: `2026-12-24T15:23:05Z`  
> **Submitter Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`  
> **Zero Raw-Text Leakage**: This file and [`curated_claim.json`](curated_claim.json) publish aggregate statistics and non-raw `row_hash` identifiers only.

## 1. Headline Summary (Live Devnode vs. Self-Audited Claim)

| Tier / Metric | Rows | Intents | Notes |
| --- | ---: | ---: | --- |
| Total rows submitted to devnode | **7,048** | 142 | All waves (Dec 20 – Dec 24 UTC) |
| Live `eligible` on devnode | **4,649** | 137 | `5` submitted intents currently have `0` eligible rows (listed below) |
| **Primary Self-Audited Claim** | **4,147** | **124** | Excludes all `quarantine`, `rejected`, `superseded`, AND Day-1 legacy Waves 1–3 (`502` rows with early length skew) |
| **Strict Anti-Shortcut Core (Waves 7–9)** | **2,048** | **37** | `0.00%` `chosen == truth` verbatim rate (`1,990` Waves 7–8 + `58` Wave 9) |

## 2. Honest Per-Era Breakdown (Devnode Live Readback + Local Shortcut Regime)

We report per-wave lexical distributions honestly rather than treating the pooled average (`45.2%`) as uniform shortcut neutralization:

| Era (UTC Date) | `eligible` | `quarantine` | `rejected` | `superseded` | Claimed? | Local Lexical / Length Characteristics |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `era1_waves1_3_legacy` (`2026-12-20`) | 502 | 0 | 3 | 3 | **Self-Excluded** | Early length skew (`72.7–99.2%` `len(chosen) > len(rejected)`) & `80.5–98.3%` `ref-overlap` |
| `era2_waves4_6_length_balanced` (`2026-12-21`) | 2,099 | 0 | 0 | 0 | **Claimed (Tier 2)** | Balanced length (`50.0–50.3%`); direct factual `ref-overlap` (`95.3–96.1%`); `0%` rejection |
| `era3_waves7_8_antishortcut_goldilocks` (`2026-12-22`) | 1,990 | 1,855 | 397 | 7 | **Claimed (Core)** | `0.00%` `chosen == truth`; anti-shortcut paraphrase regime (`4.4–17.4%` `ref-overlap`); includes 22 keyless `truth_source` YAMLs |
| `era4_wave9_balanced_topup` (`2026-12-24`) | 58 | 120 | 14 | 0 | **Claimed (Core)** | Balanced length (`50.0%`), `0.00%` `chosen == truth`, `~42.2%` `ref-overlap`; honestly disclosing `14` devnode rejections |

## 3. Intents with `0` Live `eligible` Rows (`5` — Explicitly Not Claimed)

- `CLOUD_RESOURCE_USAGE_GENERAL`
- `ENTITY_EXTRACTION_GENERAL`
- `FX_NOW_EUR`
- `PORT_SCAN_AUDIT_GENERAL`
- `THREAT_INTELLIGENCE_INDICATOR`

## 4. Complete Self-Audit Exclusions (`2,901` rows excluded from `7,048` submitted)

| Exclusion Reason | Rows Excluded |
| --- | ---: |
| `non_eligible_devnode_quarantine` | 1,975 |
| `non_eligible_devnode_rejected` | 414 |
| `non_eligible_devnode_superseded` | 10 |
| `self_excluded_era1_waves1_3_early_length_skew` | 502 |
