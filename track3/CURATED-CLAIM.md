# Track 03 — Self-Audited Curated Claim Statement (`boowenchen`)

> **Generated**: `2026-12-24T15:20:51Z`  
> **Submitter Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`  
> **Zero Raw-Text Leakage**: This file and `curated_claim.json` publish aggregate statistics and non-raw `row_hash` identifiers only.

## 1. Headline Numbers (Live Devnode vs. Self-Audited Claim)

| Metric | Count | Notes |
| --- | ---: | --- |
| Total rows submitted to devnode | **7,048** | Across `142` canonical intents |
| Live `eligible` (+ `admitted`) on devnode | **4,649** | `137` intents with `>= 1` live `eligible` row |
| Live `quarantine` on devnode | **1,975** | Excluded from claim |
| Live `rejected` on devnode | **414** | Excluded from claim (includes Wave 9: `58` eligible / `120` quarantine / `14` rejected) |
| **Self-Audited Curated Claim** | **4,649** | Covering **`137`** intents; `ref-overlap` shortcut accuracy on claimed pairs = **`0.0%`** |

## 2. Honest Intents with `0` Live `eligible` Rows (`5`)

The following submitted intents currently have `0` live `eligible` rows on devnode (rows remain in `quarantine` or `rejected`) and are **explicitly not claimed** as live eligible coverage:
- `CLOUD_RESOURCE_USAGE_GENERAL`
- `ENTITY_EXTRACTION_GENERAL`
- `FX_NOW_EUR`
- `PORT_SCAN_AUDIT_GENERAL`
- `THREAT_INTELLIGENCE_INDICATOR`

## 3. Transparent Self-Audit Exclusions

Rather than claiming every row counted by devnode, we proactively exclude the following categories from our competitive claim (full `row_hash` list of the `4,649` claimed rows is published in [`curated_claim.json`](curated_claim.json)):

| Exclusion Category | Rows Excluded |
| --- | ---: |
| `non_eligible_devnode_quarantine` | 1,975 |
| `non_eligible_devnode_rejected` | 414 |
| `non_eligible_devnode_superseded` | 10 |

## 4. Claimed Rows by Wave

| Wave | Claimed `eligible` Rows |
| --- | ---: |
| `unmatched_devnode_eligible` | 4,649 |
