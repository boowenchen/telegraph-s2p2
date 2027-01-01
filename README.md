# Telegraph Protocol — Season II Part 2 (`boowenchen`)

End-to-end verifiable submission across **Track 01 (Miners)**, **Track 02 (Evaluator Adapters)**, **Track 03 (Evaluation Pool)**, and **Track 04 (Smart Contract Security — Private Advisories)** on Ethereum Sepolia (`chainId: 11155111`).

- **Submitter Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **GitHub / Discord**: [`boowenchen`](https://github.com/boowenchen) · Discord `bowen0715` · Guild `Telegraph 10,000 #198`
- **Anjoman On-Chain Badges**: **5× Diamond** (`Vanguard`, `Arena Champion`, `Grand Champion`, `Quartermaster 134`, `Sharpshooter 0.9991`) · **2× Gold** (`Conqueror`, `Ironclad`)
- **Miner Edge Runtime**: `https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev` (`/health`)
- **Evaluator Adapter Runtime**: `https://t2.sidecoo.com/health` (Oracle Cloud Phoenix ARM64, deterministic `adapterexec` ABI 4)
- **One-Command Audit**: `python3 verify.py --judge` (zero dependencies, zero API keys — see [`JUDGE.md`](JUDGE.md))
- **Demo (`v2.0-demo`)**: [`v2.0-demo` Release](https://github.com/boowenchen/telegraph-s2p2/releases/tag/v2.0-demo) ([`DEMO.md`](DEMO.md))
- **License**: Apache-2.0

---

## Live Overview (`2027-01-01 UTC` · Pre-Deadline Snapshot)

| Track | Architecture & Artifacts | Live State on Devnode & Anjoman | Key Files |
| --- | --- | --- | --- |
| **Track 01 · Miners** | **124 active dedicated miners** across `123–126` scored canonical intents on `138` Cloudflare Workers edge routes (`$0.01` test USDC floor, 4-tier `$0` free LLM failover + deterministic public APIs) | **`#2–#3` globally** — Epochs 321–323: **`#2` (`50.83–52.16` pts)**; Epoch 326: **`#3` (`45.51` pts, `2.40×` `#7`)**; `0` disqualified, `0` YAML hash mismatches · **`130` Anjoman `MINER` entries (`124/124` active covered)** | [`miners/`](miners/), [`worker/index.js`](worker/index.js) |
| **Track 02 · Evaluators** | Pinned foundation `minicheck-deberta-v3-large-512-with-ref-v1` (ABI 4 `foundation_engine.wasm` `95436331...`), `0-ULP` bit-exact `adapterexec` on Oracle Cloud Phoenix ARM64 (`https://t2.sidecoo.com`) | **`#2` globally with `40` active Champions (`14` at `100.0%` unbreakable score, `40×` `#4`)** + **`135` pending (`v18` wave `#3323–#3430` actively grading)** · **`134/134` (`100%`) intent coverage** · **`480/480` Anjoman `WASM` entries (`0` Keccak mismatches)** | [`adapters/`](adapters/), [`track2/`](track2/) |
| **Track 03 · Eval Pool** | Multi-source public-API preference pairs (Waves 1–17) + **`320+` live HTTP-200 verified keyless public API `truth_source` YAMLs** (Waves 7–19, `0` raw text published) | **`#3` globally** — **`15,747+` live `eligible + admitted` rows** (`65,857` total submitted, `33,612` graduating in quarantine, **`1.75%` lifetime reject rate**) across **`143` canonical intents** · **`185/185 = 100.00%`** live upstream audit · **`15,708+` Anjoman `EVAL` entries** (20-min Phoenix auto-sync) | [`track3/live_audit.json`](track3/live_audit.json), [`track3/inventory.json`](track3/inventory.json), [`track3/PROVENANCE.md`](track3/PROVENANCE.md) |
| **Track 04 · Security** | Static + adversarial invariant & Foundry PoC audit of `telegraphprotocol/telegraph-contracts` (`contracts/evm/**`) | **3 Private GitHub Security Advisories** (`1 Critical`, `1 High`, `1 Medium`, all `triage`, zero public leakage) | Reported privately via GitHub Advisories |
| **MCP Consumption** | Official **Claude Code (`v2.1.354`)** Integrations-page client + `@telegraphprotocol/telegraph-protocol-mcp@latest` (`v2.4.4–v2.4.5`, `$10` Sepolia test USDC escrow) | **7 distinct UTC dates** (`2026-12-20`, `12-21`, `12-22`, `12-24`, `12-27`, `12-29`, `12-31 UTC` via **Claude Code**, `6/6 PASS` `CLEAN`) | [`mcp-evidence/`](mcp-evidence/) |

---

## Track 01 — Miners (`124` Active Miners · `138` Edge Routes · `#2–#3` Globally)

All miners run on a single Cloudflare Workers edge runtime ([`worker/index.js`](worker/index.js), `138` live routes, `0` disqualified) with parallel multi-upstream failover, 30-second isolate caching, anti-fabrication input guards (`UNVERIFIED` / HTTP `400`), and the `$0.01` test USDC floor.

- **Specialized Domain Fleet**: Live public-API and deterministic handlers across FX (Frankfurter/ECB, ER-API), crypto spot/DEX/on-chain telemetry (Coinbase, Kraken, Binance.US, OKX, Bybit, DeFiLlama, GeckoTerminal, Ethereum RPC, Beacon), US & ASX equities (Yahoo Finance), ESPN live sports scoreboards, SEC EDGAR & XBRL, GLEIF corporate registry, World Bank & US Treasury macro, OFAC SDN + Chainalysis + UN sanctions screening, NVD + OSV/GHSA + FIRST EPSS + CISA KEV CVE triage, PubMed / Europe PMC / ClinicalTrials / OpenFDA / OpenAlex / Crossref, DNS / RDAP / SSL / DMARC / Feodo IP threat intel, Open-Meteo / ERA5 / NOAA / AviationWeather METAR, and deterministic commerce / SLA / payment / smart-contract / inventory verifiers.
- **Multi-Intent & Expansion Fleet**: Omni routers (`#7158 bc-s2p2-omni-data`, `#7159 bc-s2p2-omni-eval`, `#7374 bc-s2p2-omni-agent`), active micro-routers, and single-intent gap/question companion miners (`#7496–#7886`), reaching `#2` in Epochs 321–323 (`50.83–52.16` pts) and `#3` in Epoch 326 (`45.51` pts, `2.40×` `#7`).
- **Model Disclosure (`$0` Free-Tier Stack)**: Routes requiring evidence-grounded synthesis or domain verification use a zero-cash free-tier failover chain — Google AI Studio (`gemini-3.1-flash-lite` -> `gemini-3.5-flash-lite`, `thinkingBudget: 0`), Groq (`openai/gpt-oss-120b`), OpenRouter free pool (550B multi-model rotation), and Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fast` -> `@cf/meta/llama-3.2-3b-instruct`, plus `@cf/baai/bge-small-en-v1.5` for 384-d embeddings) — with deterministic rule-based fallback.

Full on-chain receipts and YAML hashes: [`miners/registered-miners.json`](miners/registered-miners.json).

---

## Track 02 — Evaluator Adapters (`#2` Globally · `40` Active Champions + `135` Pending · `134/134` Full Coverage)

All `480` registered LoRA-v2 adapters target pinned foundation `minicheck-deberta-v3-large-512-with-ref-v1` (SHA-256 `ec915083f2861de46875bfafee1a9c93070d81d71a91cb22689a4adb4705b726`, `max_tokens=512`), execute bit-exact on **Oracle Cloud Phoenix ARM64** via the official ABI 4 `adapterexec` engine (`foundation_engine.wasm` SHA-256 `95436331aebd81ba5db9c21aa77fdf338cafbe270d574dd1299ab98a82f369bf`, `0-ULP` parity), and serve continuously behind `https://t2.sidecoo.com` with systemd auto-restart and HTTP 200 chunked keepalive.

### Active On-Chain Champions (`40` Live · `14` at `100.00%`)

| Reg ID | Intent Family | Live Score | Reg ID | Intent Family | Live Score |
| ---: | --- | ---: | ---: | --- | ---: |
| `2131` | `GAME_RESULT` | **`100.00%`** | `2910` | `ONCHAIN_TX_LOOKUP` | `96.67%` |
| `2235` | `FARE_RULE_VERIFY` | **`100.00%`** | `3014` | `LIVE_PORT_CONGESTION` | `85.71%` |
| `2336` | `CODE_PATCH_VERIFY` | `96.55%` | `3015` | `CROSS_CHAIN_STATE_VERIFY` | **`100.00%`** |
| `3323` | `ENTITY_EXTRACTION` (`v18`) | `96.43%` | `3052` | `SENTIMENT_ANALYSIS` | `96.67%` |
| `2554` | `CREDIT_SCORE_VERIFY` | **`100.00%`** | `3056` | `REGRESSION_VERIFY` | **`100.00%`** |
| `2558` | `MEDIA_FORENSIC_VERIFY` | `88.46%` | `3058` | `SKU_IN_STOCK` | **`100.00%`** |
| `2610` | `TRANSACTION_RISK` | **`100.00%`** | `3059` | `AGENT_TASK` | **`100.00%`** |
| `2629` | `TWITTER_SEARCH` | `96.67%` | `3245` | `DOCUMENT_AUTHENTICITY` | **`100.00%`** |
| `2854` | `PORT_SCAN_AUDIT` | `96.30%` | `3247` | `WALLET_BALANCE_CHECK` | `93.10%` |
| `2858` | `TRAVEL_TRANSIT_LOCK` | `96.43%` | `3251` | `SENSOR_TELEMETRY_VERIFY` | **`100.00%`** |
| `2860` | `SECURITY_REVIEW` | `86.67%` | `3261` | `ROUTE_ETA` | `92.86%` |
| `2863` | `DNS_RECORD_LOOKUP` | **`100.00%`** | `3263` | `CRYPTO_TRANSFER_VERIFY` | `92.59%` |
| `2876` | `STORM_ALERT` | `96.67%` | `3267` | `EMBEDDING_GENERATION` | `93.33%` |
| `2878` | `ACADEMIC_SEARCH` | `93.10%` | `3281` | `AI_TEXT_DETECTION` | `95.45%` |
| `2885` | `CRYPTO_YIELD_RATE` | `96.15%` | `3282` | `CODE_GENERATION` | `80.00%` |
| `2889` | `SLA_COMPLIANCE` | `88.46%` | `3283` | `SERVER_UPTIME_MONITOR` | `96.43%` |
| `2896` | `CHATBOT_CONVERSATION` | `93.33%` | `3285` | `GRID_POWER_PRICE` | `96.55%` |
| `2898` | `IMAGE_CAPTIONING` | `96.67%` | `3290` | `CONTRACT_OBLIGATION_AUDIT` | **`100.00%`** |
| `2902` | `QUESTION_ANSWERING` | `93.33%` | `3301` | `PACKAGE_STATUS` | **`100.00%`** |
| `2909` | `INVOICE_LEDGER_RECONCILE` | `96.67%` | `3304` | `RESEARCH_QUERY` | `93.33%` |

### Multi-Brain Clean-QC Queue (`135` Pending · `v18` Actively Grading)

- **Architecture (`V14` / `V17` / `V18`)**: Multi-basin TIES / Model Soup adapters combining three orthogonal specialist brains (`V18_BEST_MAIN` `94.95%` on our frozen 1,486-pair unseen blind test suite + `V17_GUARD` `100%` floor-guard retention + `V17_FNV` hard fact/news/vendor specialist), with `0%` Track 03 training overlap.
- **Full-Spectrum Coverage & Orthogonal Defense**: Complete `134 / 134` (`100%`) Track 02 intent coverage with **`v18` (`#3323–#3430`, 98 adapters)** currently grading on Oracle Cloud Phoenix ARM64.
- **Complete On-Chain Manifest**: All `480` `.safetensors` files with Ethereum Keccak-256 hashes and Sepolia receipts are indexed in [`adapters/registered-adapters.json`](adapters/registered-adapters.json) and verified live (`0` local or on-chain mismatches) by `python3 verify.py --judge`.

---

## Track 03 — Evaluation Pool (`15,747+` Active / `65,857` Total · `143` Intents · `320+` Keyless Public API Truth Sources)

- **Breadth + Volume (`#3` Globally, `8.4×` `#4`'s Intent Breadth)**: **`15,747+` active (`15,370 eligible + 377 admitted`) rows** out of **`65,857` total submitted** (`33,612` graduating in quarantine, **`1.75%` lifetime reject rate**) across **`143` canonical intents**, with **`15,708+` `EVAL` entries synced on Anjoman** (automated 20-min Oracle Phoenix systemd timer) and **`320+` live HTTP-200 verified keyless public HTTPS API `truth_source` YAMLs** spanning `60+` intents (official exchanges, central banks, SEC EDGAR, GLEIF, OFAC/UN sanctions, NOAA/USGS/NASA hazards, Fraunhofer/UK Grid, CISA/NVD/FIRST/MITRE/OSV, Statuspage v2, OpenAlex/Crossref/PubMed/arXiv, DeFiLlama/Mempool).
- **Live Upstream Ground-Truth Verification (`185 / 185 = 100.00%`)**: Independent live re-queries in [`track3/live_audit.json`](track3/live_audit.json) verified `185 / 185` sampled rows (`0` mismatches) across 7 authoritative public APIs: `mempool.space` (`25/25`), `GLEIF Global LEI` (`25/25`), `Frankfurter/ECB` (`25/25`), `Open-Meteo ERA5` (`25/25`), `CISA KEV` (`40/40`), `SEC EDGAR` (`25/25`), and `ESPN` (`20/20`).
- **Zero Raw-Text Leakage**: Only non-raw `row_hash` inventories, aggregate provenance domains, live audit totals, and per-wave lexical statistics are published in [`track3/live_audit.json`](track3/live_audit.json), [`track3/inventory.json`](track3/inventory.json), [`track3/CURATED-CLAIM.md`](track3/CURATED-CLAIM.md), [`track3/PROVENANCE.md`](track3/PROVENANCE.md), and [`track3/shortcut_audit.json`](track3/shortcut_audit.json).

---

## Track 04 — Smart Contract Security (Private Disclosure)

Three independently verified findings in `telegraphprotocol/telegraph-contracts` (`contracts/evm/**`) — **1 Critical, 1 High, 1 Medium**, each accompanied by a deterministic Foundry PoC — were submitted exclusively via GitHub Private Security Advisories per `SECURITY.md` and `AUDIT_GUIDE.md`. Zero vulnerability details are published here.

---

## Telegraph MCP Consumption Evidence (`7` Distinct UTC Dates · Including Official Claude Code Client)

Redacted transcripts from `@telegraphprotocol/telegraph-protocol-mcp@latest` (`v2.4.4–v2.4.5`, Sepolia wallet-escrow mode, `$10` test USDC escrow tx `0xd9c34027d6816d909c24860bf8955c05130241d03f3f72a005ca7378a789b5f5`):

- [`mcp-evidence/2026-12-20-utc-mcp-wallet.json`](mcp-evidence/2026-12-20-utc-mcp-wallet.json) — Discovery, ranking, 5 paid `telegraph_ask` queries, and account reconciliation (`9/9`).
- [`mcp-evidence/2026-12-21-utc-mcp-wallet.json`](mcp-evidence/2026-12-21-utc-mcp-wallet.json) — 3 ranked `telegraph_ask` + 3 direct `telegraph_ask_miner` calls (`6597`, `6599`, `6604`) (`9/9`).
- [`mcp-evidence/2026-12-22-utc-mcp-wallet.json`](mcp-evidence/2026-12-22-utc-mcp-wallet.json) — MCP `v2.4.4` ranked queries + direct calls (`6739`, `6808`, `6805`) (`9/9`).
- [`mcp-evidence/2026-12-24-utc-mcp-wallet.json`](mcp-evidence/2026-12-24-utc-mcp-wallet.json) — MCP `v2.4.4` ranked queries + direct Wave 4 miner calls (`air-quality`, `chem-pubchem`) (`8/9`, `CLEAN`).
- [`mcp-evidence/2026-12-27-utc-mcp-wallet.json`](mcp-evidence/2026-12-27-utc-mcp-wallet.json) — MCP `v2.4.4` live fleet discovery, ranked queries (`#6601`), direct Omni router calls (`#7158`, `#7159`), and escrow reconciliation (`8/9`, `CLEAN`).
- [`mcp-evidence/2026-12-29-utc-mcp-wallet.json`](mcp-evidence/2026-12-29-utc-mcp-wallet.json) — MCP `v2.4.4` full-fleet discovery, 3 paid ranked `telegraph_ask` queries, 3 paid direct `telegraph_ask_miner` calls, and escrow reconciliation (`9/9 PASS`, `CLEAN`).
- [`mcp-evidence/2026-12-31-utc-claude-code-mcp.json`](mcp-evidence/2026-12-31-utc-claude-code-mcp.json) — **Official Integrations-page client: Claude Code (`v2.1.354`)** running `@telegraphprotocol/telegraph-protocol-mcp@latest`: opening/closing `telegraph_account`, `telegraph_find_miners` (`124` active `bc-s2p2-*`), ranked `telegraph_ask` (`CRYPTO_PRICE_USD`, `FX_NOW_EUR`), and direct `telegraph_ask_miner` (`bc-s2p2-stock-yahoo` `AAPL`) (**`6/6 PASS`, `CLEAN`**).

---

## Quick Verification

```bash
python3 verify.py --judge
```

```bash
# Spot-check live endpoints directly
curl -s https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/health
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/sec-xbrl?ticker=AAPL"
curl -s https://t2.sidecoo.com/health
curl -s https://devnode.telegraphprotocol.com/api/wasm/3301
```

---

*Cross-track isolation, blind-OOD gating, and dataset audit details are documented in [`INTEGRITY.md`](INTEGRITY.md).*
