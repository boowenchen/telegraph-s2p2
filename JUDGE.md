# Judge Evaluation Guide — Telegraph Protocol Season II · Part 2

**Builder**: `boowenchen` · **Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B` · **Chain**: Ethereum Sepolia (`11155111`) · **Diamond**: `0x72a70e949362670Bf8bceAd24eFC5b8f950aa08b`

This one-page guide maps every verifiable artifact directly to the Season II Part 2 judging rubric so any judge can audit all three tracks in under three minutes with zero API keys or private keys.

---

## 1. Three-Minute Live Verification (`python3 verify.py --judge`)

```bash
git clone https://github.com/boowenchen/telegraph-s2p2.git
cd telegraph-s2p2
python3 verify.py --judge
```

What `--judge` verifies live (fail-closed, zero dependencies beyond Python 3 stdlib):
1. **Track 01 (67 Live Edge Miners & On-Chain Integrity)**:
   - Confirms Cloudflare Workers `/health` (`routes = 67`, zero-key edge runtime).
   - Runs **11 adversarial, expansion & missing-parameter probes** (strict HTTP `400` on missing inputs, truthful `False`/`Unverified` claim rejection, live SEC EDGAR XBRL, Open-Meteo AQ, NOAA/NWS alerts, Europe PMC synthesis, deterministic base-10 purchase/invoice/contract math, and multi-RPC Ethereum queries).
   - Audits all 67 registered miners on `devnode.telegraphprotocol.com/api/miners/{id}`: exact `yaml_hash` parity with pinned GitHub raw commits and zero disqualifications.
2. **Track 02 (Live On-Chain Champion + 7 Shipped Wave 5 Public-Benchmark Adapters)**:
   - Verifies live on-chain **Champion `#1825 IMAGE_CAPTIONING`** (`22/27 = 81.48%`, dethroned incumbent!) and all 7 shipped Wave 5 public-benchmark adapters (`#1940 GRAMMAR_SPELL_CHECK`, `#1955 FACT_CHECK`, `#1958 CONTENT_VERIFICATION`, `#1966 AI_TEXT_DETECTION`, `#1972 TEXT_CLASSIFICATION`, `#1973 URL_SCAN`, `#1978 FRAUD_DETECTION`) on `devnode.telegraphprotocol.com/api/wasm/{id}`.
   - Recomputes full Ethereum Keccak-256 (`0x01` domain separator) of every `.safetensors` artifact and matches it against local manifests and live on-chain `wasm_hash`.
   - Verifies live health of the permanent Cloudflare Named Tunnel (`https://t2.sidecoo.com/health`) running official `adapterexec`.
3. **Track 03 (`4,441` Pure `eligible` Rows Across `137/137` Intents)**:
   - Queries live `devnode.telegraphprotocol.com/api/evalpool/submissions/mine` confirming **`4,441` pure `eligible` rows** across all **`137/137`** active canonical intents (100% catalog coverage).
   - Audits whole-corpus anti-shortcut stats (`track3/shortcut_audit.json`: `ref-overlap = 44.71%`, `chosen == truth = 0.51%`, `32` keyless `truth_source` YAMLs) with zero raw prompts exposed.
4. **End-to-End Telegraph MCP Escrow Proof (3 Distinct UTC Dates)**:
   - Verifies redacted `@telegraphprotocol/telegraph-protocol-mcp@latest` (`v2.4.4`) wallet-escrow transcripts across `2026-12-20`, `2026-12-21`, and `2026-12-22 UTC` (`27/27` calls, `CLEAN` secret-leak check).

---

## 2. Rubric Alignment Summary

| Track | Official Judging Focus | Delivered Engineering Evidence |
|---|---|---|
| **Track 01 — Miners** | Authoritative data, uptime, accuracy, breadth, honest failure handling | **67 distinct zero-key miners** on Cloudflare Workers edge (`0` disqualified, Epoch 249 **5 Top-3s / 13 Top-10s / `0.9108` non-zero mean** including **#1 & #2 `CRYPTO_PRICE_USD`**, **#3 `CURRENCY_EXCHANGE_CONVERT`**, **#3 `WEATHER_FORECAST_VERIFY_GENERAL`**; `25/25` regression tests PASS). |
| **Track 02 — Evaluator Adapters** | Real evaluation gain, determinism (`adapterexec`), zero leakage, generalization | **Live On-Chain Champion `#1825 IMAGE_CAPTIONING` (`81.48%`)** + **7 Shipped Wave 5 Public-Benchmark Adapters** (`#1940` BLiMP `+49.0%`, `#1955` VitaminC `+42.0%`, `#1958` VitaminC `+17.2%`, `#1966` RAID `+56.0%`, `#1972` AG News/DBpedia `+29.8%`, `#1973` Phishing URL `+47.0%`, `#1978` Enron/SMS Fraud `+50.5%`; all `McNemar p <= 9.46e-18`, all `+6.3%–15.7%` Guard gain; 3 additional benchmarks honestly held back under frozen `>= 80%` gate — [`track2/WAVE5-REPORT.md`](track2/WAVE5-REPORT.md)). |
| **Track 03 — Evaluation Pool** | Catalog coverage, primary-source provenance, low rejection rate, anti-shortcut quality | **`4,441` pure `eligible` rows across `137/137` intents (100% catalog coverage)**, 32 keyless `truth_source` YAMLs, 4 unlocked `<3`-submitter pools, whole-corpus `ref-overlap` neutralized to **`44.71%`**, `0` raw prompt leaks ([`track3/PROVENANCE.md`](track3/PROVENANCE.md)). |
| **Operational Proof & Transparency** | Reproducibility, real MCP usage, honest disclosure | One-command `verify.py --judge`, 3-day UTC MCP v2.4.4 escrow transcripts, [`v2.0-demo`](DEMO.md), per-adapter Model Cards, and [`INTEGRITY.md`](INTEGRITY.md). |

---

## 3. Cost, Latency & Architecture Profile

| Component | Runtime Host | Operational Cost | Typical Latency | Reliability & Safety |
|---|---|---|---|---|
| 67 Track 01 Miners | Cloudflare Workers Edge | `$0/mo` (Workers free tier + public APIs) | `80–450 ms` | Parallel `Promise.any` failover, 30s isolate cache, strict `400` on missing params, `$0.01` test USDC floor. |
| Track 02 Wave 5 Inference | WSL2 `adapterexec` behind `https://t2.sidecoo.com` | `$0/mo` (Cloudflare Named Tunnel) | `2.9–5.3 s` warm batch | Deterministic `engine.wasm`, 4 MiB body cap, max 256 pairs/request, HTTP 200 chunked keepalive, zero key exposure. |
| Track 03 Eval Pool Pipeline | Local Python + Foundry `cast` EIP-191 signer | `$0` (public APIs + Sepolia testnet) | 16-row sync batches | Offline `evalpool-quality-v2` + Jaccard dedup + overlap-inversion audit prior to every signed upload. |

---

## 4. Multi-Day MCP Delivery-to-Escrow Reconciliation

| UTC Date | Transcript Artifact | Queries Executed | Escrow Floor | Secret-Leak Audit |
|---|---|---|---|---|
| `2026-12-20` | [`mcp-evidence/2026-12-20-utc-mcp-wallet.json`](./mcp-evidence/2026-12-20-utc-mcp-wallet.json) | 9/9 PASS (discovery + 5 paid `telegraph_ask` + account reconciliation) | `$0.01` Sepolia testUSDC | `CLEAN` |
| `2026-12-21` | [`mcp-evidence/2026-12-21-utc-mcp-wallet.json`](./mcp-evidence/2026-12-21-utc-mcp-wallet.json) | 9/9 PASS (3 ranked `telegraph_ask` + 3 direct `telegraph_ask_miner`) | `$0.01` Sepolia testUSDC | `CLEAN` |
| `2026-12-22` | [`mcp-evidence/2026-12-22-utc-mcp-wallet.json`](./mcp-evidence/2026-12-22-utc-mcp-wallet.json) | 9/9 PASS (`v2.4.4`, 3 ranked + 3 direct Wave 2/3 miner calls) | `$0.01` Sepolia testUSDC | `CLEAN` |
