# Data Integrity & Cross-Track Isolation (`boowenchen`)

- **Updated**: `2026-12-29 UTC`
- **Submitter Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **Scope**: Track 02 / Track 03 corpus separation, blind-OOD pre-ship gating, Track 03 per-batch lexical statistics, foundation determinism, and credential hygiene.

---

## 1. Track 02 / Track 03 Separation & Pre-Ship Gating

| Audit Check | Measured Result | Gate | Status |
| --- | --- | --- | --- |
| Track 02 Waves 1–4 corpora vs. Track 03 prompts | `11,480 × 2,605` checked: `0` exact, `0` near-duplicate (`max Jaccard 0.4000`) | `== 0`, `< 0.70` | **PASS** |
| Track 02 Wave 5 Public-Benchmark Series (`#1955, #1958, #1972, #2210–#2214`) | Trained, validated, and gated 100% on open-licensed academic benchmarks (`VitaminC`, `RAID`, `Enron/UCI SMS`, `BLiMP`, `AG News/DBpedia-14`) — `0` Track 03 rows accessed (`track2/wave5_dataset_audit.json`, `track2/wave5b_dataset_audit.json`) | `== 0` | **PASS** |
| Track 02 `v6_natural` Dual-Regime & Pure-Natural-Prose Series (`#2229–#2345`) | `0%` Track 03 reuse; `--check-data --allow-no-reference` verified; `58 PASS_SHIP / 67 evaluated` (`adapters/v6_natural/GATE_REPORT_V6_NATURAL_ALL.json`) | `== 0` | **PASS** |
| Independent Blind-OOD Audit (Waves 8–9, `adapters/v6_natural/OOD_AUDIT_REPORT.json`) | Every Wave 8–9 adapter is audited on unseen pure-natural-prose pairs prior to upload/registration (`24 APPROVE_SHIP`; `3 HOLD_OOD_FAIL` — `COMMERCE_PURCHASE_VERIFY`, `CRYPTO_YIELD_RATE`, `SLA_COMPLIANCE` — withheld locally and not shipped) | `APPROVE_SHIP` only | **PASS** |
| Early Frozen-Gate Discipline | Earlier adapters failing accuracy, generalization, or margin gates (`FINANCIAL_DATA`, `CHAT_COMPLETION`, `CONTRACT_OBLIGATION_AUDIT`, `DELIVERY_WINDOW_VERIFY`, `hv4_AI_TEXT_DETECTION`) were held back locally | Frozen gates | **PASS** |

*Note*: An early Wave 4 screening script (`track2/train_wave4_sniper_pk.sh`) performed offline comparison checks against local eval-pool slices without training on Track 03 rows. From Wave 5 onward (`2026-12-22`), all Track 02 training, validation, and release gating runs exclusively on independent public benchmarks, symmetric domain sets, and unseen blind-OOD pairs.

---

## 2. Track 03 Quality & Provenance Profile (`2026-12-29 UTC`)

Non-raw inventory and aggregate audits live in [`track3/CURATED-CLAIM.md`](track3/CURATED-CLAIM.md), [`track3/curated_claim.json`](track3/curated_claim.json), [`track3/PROVENANCE.md`](track3/PROVENANCE.md), and [`track3/shortcut_audit.json`](track3/shortcut_audit.json):

| Metric | Value | Notes |
| --- | --- | --- |
| Live devnode active rows | **`10,638`** across **`142/142` intents** | `10,636 eligible + 2 admitted` (`24,994` total submitted; `13,297` quarantine, `1,049` rejected = `4.20%`, `10` superseded) |
| Curated primary set (`Waves 4–14b`) | **`10,136` rows** (`8,037` Waves 7–14b core) | Excludes all non-eligible rows and `502` early Day-1 legacy rows |
| Length parity (`Waves 4–6`, `9–14b`) | **`49.65% – 50.11%`** `chosen > rejected` (`46.97%` overall) | Enforced offline prior to signing |
| `chosen == truth` verbatim rate | **`0.12%` overall (`0.00%` in Waves 7–14b)** | Strictly enforced on every anti-shortcut & multi-source batch |
| Forbidden `source_kind` (`llm`, `synthetic`, `generated`, `model`) | **`0`** | Blocked pre-upload |
| Raw eval-pool text in public repo | **`0`** | Only `row_hash`, `intent_id`, `status`, and authoritative public source domains published |

---

## 3. Foundation Compliance & Determinism

- **Pinned Foundation**: Every adapter targets `minicheck-deberta-v3-large-512-with-ref-v1` (SHA-256 `ec915083f2861de46875bfafee1a9c93070d81d71a91cb22689a4adb4705b726`). Foundation weights are never redistributed.
- **Bit-Exact Verification & ABI 4 Cloud Serving**: Every submitted `.safetensors` file passes double-run bit-exact scoring via official `adapterexec` on Oracle Cloud Phoenix ARM64 (`foundation_engine.wasm` SHA-256 `95436331aebd81ba5db9c21aa77fdf338cafbe270d574dd1299ab98a82f369bf`, `0-ULP` parity) and matches its on-chain Ethereum Keccak-256 hash (`0/116` mismatches).
- **Permanent Endpoint**: Served via Cloudflare Named Tunnel `https://t2.sidecoo.com` (`4 MiB` body cap, `256` pairs/batch, HTTP 200 chunked keepalive, `systemd` managed).

---

## 4. Secret & Credential Hygiene

- Zero private keys, mnemonics, JWTs, or API keys exist in git history or the working tree.
- All **6 distinct UTC dates** of MCP wallet-escrow transcripts (`7` files in [`mcp-evidence/`](mcp-evidence/)) are scrubbed (`anjoman_<REDACTED>`) and pass `verify.py --judge` (`CLEAN`).
