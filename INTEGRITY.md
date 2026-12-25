# Data Integrity & Cross-Track Isolation (`boowenchen`)

- **Updated**: `2026-12-24 UTC`
- **Submitter Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **Scope**: Track 02 / Track 03 corpus separation, Track 03 per-batch lexical statistics, foundation determinism, and credential hygiene.

---

## 1. Track 02 / Track 03 Separation

| Audit Check | Measured Result | Gate | Status |
| --- | --- | --- | --- |
| Track 02 Waves 1–4 corpora vs. Track 03 prompts | `11,480 × 2,605` checked: `0` exact, `0` near-duplicate (`max Jaccard 0.4000`) | `== 0`, `< 0.70` | **PASS** |
| Track 02 Wave 5 Public-Benchmark Series (`#1955, #1958, #1972`) | Trained, validated, and gated 100% on open-licensed academic benchmarks (`VitaminC`, `AG News/DBpedia-14`) — `0` Track 03 rows accessed (`track2/wave5_dataset_audit.json`, `track2/wave5b_dataset_audit.json`) | `== 0` | **PASS** |
| Track 02 Permanent-Endpoint Challengers (`#2072–#2090`, `#2093–#2094`, `#2102`, `#2122`) | Symmetric 50/50 `--check-data`-passing datasets checked against all Track 03 prompts: `0` overlap; `#2093 CODE_GENERATION` (`79% → 99%`, `68/70` Guard), `#2094 VULNERABILITY_TRIAGE` (`74% → 100%`, `67/70` Guard), `#2102 LOAN_INTEREST_RATE_QUOTE` (`74% → 100%`, `68/70` Guard), and `#2122 URL_SCAN` (`53% → 100%`, `68/70` Guard, `15/15` natural probe) verified bit-exact via live `adapterexec` | `== 0` | **PASS** |
| Pre-Submission Gating Discipline | Adapters failing frozen accuracy, generalization, or head-to-head margin gates (`FINANCIAL_DATA`, `CHAT_COMPLETION`, `CONTRACT_OBLIGATION_AUDIT`, `DELIVERY_WINDOW_VERIFY`, `hv4_AI_TEXT_DETECTION`) were held back rather than shipped | Frozen gates | **PASS** |
| Submission Hygiene | Retired/superseded registrations (`21` miners, `16` adapters) withdrawn from Anjoman so active listings reflect live, maintained artifacts | Active-only | **PASS** |

*Note*: An earlier Wave 4 screening helper (`track2/train_wave4_sniper_pk.sh`) performed offline comparison checks against local eval-pool slices without training on Track 03 rows. From Wave 5 onward (`2026-12-22`), all Track 02 training, validation, and release gating runs exclusively on independent public benchmarks and symmetric domain sets.

---

## 2. Track 03 Quality & Provenance Profile

Non-raw inventory and aggregate audits live in [`track3/CURATED-CLAIM.md`](track3/CURATED-CLAIM.md), [`track3/curated_claim.json`](track3/curated_claim.json), and [`track3/shortcut_audit.json`](track3/shortcut_audit.json):

| Metric | Value | Notes |
| --- | --- | --- |
| Live devnode active rows | **`4,660`** across **`142/142` intents** | `4,658 eligible + 2 admitted` (`7,091` total submitted; `1,992` quarantine, `429` rejected, `10` superseded) |
| Curated primary set (Waves 4–11) | **`4,158` rows** (`2,059` anti-shortcut core) | Excludes all non-eligible rows and 502 early Day-1 rows |
| Per-wave `ref-overlap` distribution | Pooled `~45.2%` across 3 batch regimes | Waves 1–6: `80.5–98.3%` factual overlap; Waves 7–8: `4.4–17.4%` anti-shortcut paraphrase; Waves 9–10: balanced length & overlap |
| `chosen == truth` verbatim rate | `0.50%` overall (`0.00%` in Waves 7–10) | Enforced offline prior to signing |
| Forbidden `source_kind` (`llm`, `synthetic`, `generated`, `model`) | `0` | Blocked pre-upload |
| Raw eval-pool text in public repo | `0` | Only `row_hash`, `intent_id`, `status`, and source domains published |

---

## 3. Foundation Compliance & Determinism

- **Pinned Foundation**: Every adapter targets `minicheck-deberta-v3-large-512-with-ref-v1` (SHA-256 `ec915083f2861de46875bfafee1a9c93070d81d71a91cb22689a4adb4705b726`). Foundation weights are never redistributed.
- **Bit-Exact Verification**: Every submitted `.safetensors` file passes double-run bit-exact scoring via official `adapterexec` (`adapters/*.verify.json`, `adapters/wave5/*.verify.json`) and matches its on-chain Ethereum Keccak-256 hash.
- **Endpoint Serving**: Active challengers and the `#1825` champion mirror serve from Cloudflare Named Tunnel `https://t2.sidecoo.com` (`4 MiB` body cap, `256` pairs/batch, HTTP 200 chunked keepalive).

---

## 4. Secret & Credential Hygiene

- Zero private keys, mnemonics, JWTs, or API keys exist in git history or the working tree.
- All 4 UTC days of MCP wallet-escrow transcripts in [`mcp-evidence/`](mcp-evidence/) are scrubbed (`anjoman_<REDACTED>`) and pass `verify.py --judge` (`CLEAN`).
