# Data Integrity & Cross-Track Isolation (`boowenchen`)

- **Updated**: `2027-01-01 UTC`
- **Submitter Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **Scope**: Track 02 / Track 03 corpus separation, multi-brain blind-OOD pre-ship gating, Track 03 live upstream verification, ABI 4 determinism, private security disclosure hygiene, and credential scrubbing.

---

## 1. Track 02 / Track 03 Separation & Pre-Ship Gating

| Audit Check | Measured Result | Gate | Status |
| --- | --- | --- | --- |
| Track 02 Waves 1–4 corpora vs. Track 03 prompts | `11,480 × 2,605` checked: `0` exact, `0` near-duplicate (`max Jaccard 0.4000`) | `== 0`, `< 0.70` | **PASS** |
| Track 02 Wave 5 Public-Benchmark Series (`#1955, #1958, #1972, #2210–#2214`) | Trained, validated, and gated 100% on open-licensed academic benchmarks (`VitaminC`, `RAID`, `Enron/UCI SMS`, `BLiMP`, `AG News/DBpedia-14`) — `0` Track 03 rows accessed | `== 0` | **PASS** |
| Track 02 `v6_natural`, `v11`, `v14`, `v17`, and `v18` Multi-Brain Series (`#2229–#3430`) | `0%` Track 03 reuse; evaluated offline against a frozen **1,486-pair unseen blind test suite** (`G70` floor guard `70` + `NOREF` `438` + `REF` `438` + `FACT/NEWS/VEND` `300` + `T3` `240`) prior to registration | `== 0` overlap + blind gate | **PASS** |
| Independent Blind-OOD Audit (Waves 8–9, `adapters/v6_natural/OOD_AUDIT_REPORT.json`) | `24 APPROVE_SHIP`; `3 HOLD_OOD_FAIL` withheld locally and never shipped | `APPROVE_SHIP` only | **PASS** |
| Early Frozen-Gate Discipline | Adapters failing accuracy, floor-guard, or margin gates were held back locally rather than registered | Frozen gates | **PASS** |

*Note*: An early Wave 4 screening script (`track2/train_wave4_sniper_pk.sh`) ran offline checks against local eval-pool slices without training on Track 03 rows. From Wave 5 (`2026-12-22`) through V18 (`2026-12-31`), all Track 02 training, multi-basin TIES/soup blending, and release gating run strictly on independent corpora and unseen blind-OOD evaluation splits.

---

## 2. Track 03 Quality, Provenance & Live Upstream Audit (`2027-01-01 UTC`)

Non-raw inventory and aggregate audits live in [`track3/live_audit.json`](track3/live_audit.json), [`track3/inventory.json`](track3/inventory.json), [`track3/CURATED-CLAIM.md`](track3/CURATED-CLAIM.md), [`track3/PROVENANCE.md`](track3/PROVENANCE.md), and [`track3/shortcut_audit.json`](track3/shortcut_audit.json):

| Metric | Value | Notes |
| --- | --- | --- |
| Live devnode active rows | **`15,747+`** across **`143` intents** | `15,370 eligible + 377 admitted` (`65,857` total submitted; `33,612` pending curation, `1,150` rejected = **`1.75%`**) |
| Keyless public API `truth_source` YAMLs | **`320+`** across **`60+` intents** | Every endpoint live-probed (`HTTP 200`, `>10 B`) and deduplicated prior to EIP-191 signed submission (`0` rejected) |
| Live upstream API cross-verification ([`track3/live_audit.json`](track3/live_audit.json)) | **`185 / 185 = 100.00%`** (`0` mismatches) | Independent live re-queries across 7 authoritative public APIs: `mempool.space` (`25/25`), `GLEIF` (`25/25`), `Frankfurter/ECB` (`25/25`), `Open-Meteo ERA5` (`25/25`), `CISA KEV` (`40/40`), `SEC EDGAR` (`25/25`), and `ESPN` (`20/20`) |
| Length parity (`Waves 4–6`, `9–17`) | **`~50/50`** `chosen > rejected` | Enforced offline prior to signing (`50.0%` on Wave 17 9,669-row multi-source batch) |
| `chosen == truth` verbatim rate | **`0.00%`** across all multi-source waves | Strictly enforced on every anti-shortcut & multi-source batch |
| Forbidden `source_kind` (`llm`, `synthetic`, `generated`, `model`) | **`0`** | Blocked pre-upload |
| Raw eval-pool text in public repo | **`0`** | Only `row_hash`, `intent_id`, `status`, and authoritative public source domains published |

---

## 3. Foundation Compliance & Determinism

- **Pinned Foundation**: Every adapter targets `minicheck-deberta-v3-large-512-with-ref-v1` (SHA-256 `ec915083f2861de46875bfafee1a9c93070d81d71a91cb22689a4adb4705b726`). Foundation weights are never redistributed.
- **Bit-Exact Verification & ABI 4 Cloud Serving**: All **`480 / 480`** registered `.safetensors` adapters pass double-run `0-ULP` bit-exact scoring via official `adapterexec` on Oracle Cloud Phoenix ARM64 (`foundation_engine.wasm` SHA-256 `95436331aebd81ba5db9c21aa77fdf338cafbe270d574dd1299ab98a82f369bf`) and match their on-chain Ethereum Keccak-256 hashes (`0 / 480` local or on-chain mismatches in `verify.py`).
- **Permanent Endpoint**: Served via Cloudflare Named Tunnel `https://t2.sidecoo.com` (`4 MiB` body cap, `256` pairs/batch, HTTP 200 chunked keepalive, `systemd` managed).

---

## 4. Secret Hygiene & Responsible Disclosure

- Zero private keys, mnemonics, JWTs, or API keys exist in git history or the working tree.
- All **7 distinct UTC dates** of MCP transcripts in [`mcp-evidence/`](mcp-evidence/) are scrubbed (`anjoman_<REDACTED>`) and pass `verify.py --judge` (`CLEAN`).
- Smart Contract Security findings (Track 04) were reported exclusively through GitHub Private Security Advisories on `telegraphprotocol/telegraph-contracts`; zero exploit details, PoCs, or vulnerability specifics are disclosed in this repository.
