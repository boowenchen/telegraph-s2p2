# Telegraph Protocol — Season II Part 2 (`boowenchen`)

End-to-end verifiable submission across **Track 01 (Miners)**, **Track 02 (Evaluator Adapters)**, and **Track 03 (Evaluation Pool)** on Ethereum Sepolia (`chainId: 11155111`).

- **Submitter Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **GitHub / Discord**: [`boowenchen`](https://github.com/boowenchen) · Discord `bowen0715`
- **Miner Edge Runtime**: `https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev` (`/health`)
- **Evaluator Adapter Runtime**: `https://t2.sidecoo.com/health` (Oracle Cloud Phoenix ARM64, deterministic `adapterexec` ABI 4)
- **One-Command Audit**: `python3 verify.py --judge` (zero dependencies, zero API keys — see [`JUDGE.md`](JUDGE.md))
- **Demo (`v2.0-demo`)**: [`v2.0-demo` Release](https://github.com/boowenchen/telegraph-s2p2/releases/tag/v2.0-demo) ([`DEMO.md`](DEMO.md))
- **License**: Apache-2.0

---

## Live Overview (`2026-12-29 UTC`)

| Track | Architecture & Artifacts | Live State on Devnode & Anjoman | Key Files |
| --- | --- | --- | --- |
| **Track 01 · Miners** | **110 active miners** across **125 canonical intents** (`78` specialized domain miners + `3` multi-intent Omni routers + `8` active 2-intent micro-routers + `21` active single-intent expansion miners) on `138` Cloudflare Workers edge routes at `$0.01` test USDC floor | **`#4` overall** (`45.11` in Epoch 298 across `133` intents, `top3=37`, `top10=67`, `0` disqualified, `0` YAML hash mismatches) · **`116` Anjoman `MINER` submissions** (`110/110` active covered) | [`miners/`](miners/), [`worker/index.js`](worker/index.js) |
| **Track 02 · Evaluators** | Pinned foundation `minicheck-deberta-v3-large-512-with-ref-v1` (ABI 4 engine `95436331...`), bit-exact `adapterexec` on Oracle Phoenix ARM64 (`https://t2.sidecoo.com`) | **`5` active Champions** (`#1825`, `#1955`, `#2089`, `#2122`, `#2131`) + **`62` pending challengers** anchored by **`56` `v6_natural` LoRA-v2 adapters (`#2229–#2345`)** (`93+` Anjoman `WASM` submissions; `0` Keccak mismatches) | [`adapters/`](adapters/), [`track2/`](track2/) |
| **Track 03 · Eval Pool** | Multi-source public-API preference pairs & `35` keyless `truth_source` YAMLs with authoritative public provenance (`0` raw text published) | **`10,638` live `eligible + admitted` rows across all `142/142` canonical intents (`100%` catalog coverage)** — **`#1` breadth & `#3` volume** (`4.20%` lifetime reject rate) · **`10,605+` Anjoman `EVAL` entries** | [`track3/CURATED-CLAIM.md`](track3/CURATED-CLAIM.md), [`track3/PROVENANCE.md`](track3/PROVENANCE.md) |
| **MCP Consumption** | Wallet-escrow queries via `@telegraphprotocol/telegraph-protocol-mcp@latest` (`v2.4.4`, `$10` Sepolia test USDC escrow) | **6 distinct UTC dates** (`2026-12-20`, `2026-12-21`, `2026-12-22`, `2026-12-24`, `2026-12-27`, `2026-12-29 UTC`, latest `9/9 PASS` `CLEAN`) | [`mcp-evidence/`](mcp-evidence/) |

---

## Track 01 — Miners (`110` Active Miners · `125` Canonical Intents · `138` Edge Routes)

All miners run on a single Cloudflare Workers edge runtime ([`worker/index.js`](worker/index.js), `138` live routes, `89/89` HTTP 200 smoke checks) with parallel multi-upstream failover, 30-second isolate caching, anti-fabrication input guards (`UNVERIFIED` / HTTP `400`), and the `$0.01` test USDC floor.

- **Specialized Domain Fleet (`78` active miners)**: Live public-API and deterministic handlers across FX (Frankfurter, ER-API), crypto spot/DEX/on-chain telemetry (Coinbase, Kraken, Binance.US, OKX, Bybit, DeFiLlama, GeckoTerminal, Ethereum RPC, Beacon), US & ASX equities (Yahoo Finance), ESPN live sports scoreboards (with explicit date parsing), SEC EDGAR & XBRL, GLEIF corporate registry, World Bank & US Treasury macro, OFAC SDN + Chainalysis + UN sanctions screening, NVD + OSV/GHSA + FIRST EPSS + CISA KEV CVE triage, PubMed / Europe PMC / ClinicalTrials / OpenFDA / OpenAlex / Crossref, DNS / RDAP / SSL / DMARC / Feodo IP threat intel, Open-Meteo / ERA5 / NOAA / AviationWeather METAR (including multi-day date offsets), and deterministic commerce / SLA / payment / smart-contract / inventory verifiers.
- **Multi-Intent & Expansion Fleet (`32` active miners)**:
  - `3` Omni routers (`#7158 bc-s2p2-omni-data`, `#7159 bc-s2p2-omni-eval`, `#7374 bc-s2p2-omni-agent`).
  - `8` active 2-intent micro-routers (`#7409–#7411, #7413, #7415–#7416, #7419–#7420`).
  - `21` active single-intent expansion miners (`bc-s2p2-s02..s40`, `bc-s2p2-r01..r19`, `#7496–#7559`), expanding live coverage to `125` distinct canonical intents with zero disqualified miners.
- **Epoch 299 Edge Hardening**: Upgraded 16 domain handlers in-place (`corp-gleif`, `honeypot-fraud`, `goplus-addr`, `sc-audit`, `vies-vat`, `reserves-defillama`, `cloud-usage`, `uptime-monitor`, `sports-score`, `cross-chain`, `shipment-risk`, `invoice-reconcile`, `evm-gas`, `payment-verify`, `biomed-pubmed`, `weather-openmeteo`) to handle free-text `question`/`query` inputs, multi-chain prompts, explicit dates, and scholarly relevance ranking without re-registration.
- **Model Disclosure (`$0` Free-Tier Stack)**: Routes requiring evidence-grounded synthesis or domain verification use a 4-tier free-tier failover chain — Google AI Studio (`gemini-3.1-flash-lite` -> `gemini-3.5-flash-lite`, `thinkingBudget: 0`), Groq (`openai/gpt-oss-120b`), OpenRouter (`google/gemma-4`), and Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fast` -> `@cf/meta/llama-3.2-3b-instruct`, plus `@cf/baai/bge-small-en-v1.5` for 384-d embeddings) — with deterministic rule-based fallback.

Full on-chain receipts and YAML hashes: [`miners/registered-miners.json`](miners/registered-miners.json).

---

## Track 02 — Evaluator Adapters (`5` Active Champions + `62` Pending Challengers)

All adapters target pinned foundation `minicheck-deberta-v3-large-512-with-ref-v1` (SHA-256 `ec915083f2861de46875bfafee1a9c93070d81d71a91cb22689a4adb4705b726`, `max_tokens=512`), run on **Oracle Cloud Phoenix ARM64** using the official ABI 4 deterministic `adapterexec` engine (`foundation_engine.wasm` SHA-256 `95436331aebd81ba5db9c21aa77fdf338cafbe270d574dd1299ab98a82f369bf`, `0-ULP` bit-exact parity), and serve continuously behind `https://t2.sidecoo.com` with systemd auto-restart and HTTP 200 chunked keepalive.

### Active On-Chain Champions (`5`)

| Reg ID | Intent Family | Live Score | Notes & Live Serving Endpoint |
| --- | --- | ---: | --- |
| **`1825`** | `IMAGE_CAPTIONING` | **`81.48%`** (`22/27`) | Active Champion; permanent mirror at `https://t2.sidecoo.com/run/IMAGE_CAPTIONING` |
| **`1955`** | `FACT_CHECK` | **`96.67%`** (`29/30`) | Active Champion (won tie-break `28/30 vs 27/30`); VitaminC (`CC BY-SA 3.0`), `https://t2.sidecoo.com/run/wave5_FACT_CHECK` |
| **`2089`** | `CRYPTO_TRANSFER_VERIFY` | **`88.46%`** (`23/26`) | Active Champion; symmetric domain LoRA-v2, `https://t2.sidecoo.com/run/s2b_CRYPTO_TRANSFER_VERIFY` |
| **`2122`** | `URL_SCAN` | **`66.67%`** | Active Champion; hard-domain LoRA-v2, `https://t2.sidecoo.com/run/hv4_URL_SCAN` |
| **`2131`** | `GAME_RESULT` | **`100.00%`** | Active Champion; hard-domain LoRA-v2, `https://t2.sidecoo.com/run/hv5_GAME_RESULT` |

### `v6_natural` Dual-Regime & Pure-Natural-Prose Series (`56` Shipped Adapters · `#2229–#2345`)

- **Training & Blending**: Dual-LR (`1e-4`, `6e-5`) + SVD-LoRA Souping + 4-point WiSE-FT (`rank=16, alpha=32`, `0%` Track 03 reuse, `--check-data --allow-no-reference` verified) across 67 evaluated families (`58 PASS_SHIP` in [`adapters/v6_natural/GATE_REPORT_V6_NATURAL_ALL.json`](adapters/v6_natural/GATE_REPORT_V6_NATURAL_ALL.json)).
- **Independent Blind-OOD Pre-Ship Gate**: Wave 8–9 pure-natural-prose adapters (`2,140` pairs/family, `rank=16, alpha=32`) undergo an independent blind out-of-distribution audit before upload or on-chain registration ([`adapters/v6_natural/OOD_AUDIT_REPORT.json`](adapters/v6_natural/OOD_AUDIT_REPORT.json): `24 APPROVE_SHIP`, `3 HOLD_OOD_FAIL` withheld locally rather than shipped).
- **Latest Wave 9 Audited Shipments (`#2336–#2345`)**:

| Reg ID | Intent Family | Held-Out No-Ref Gain | Blind OOD Acc | Blind OOD Margin (`Base -> Tuned`) |
| --- | --- | ---: | ---: | ---: |
| **`2336`** | `CODE_PATCH_VERIFY` | `+43.12%` | `87.5%` | `+2.82 -> +8.99` |
| **`2337`** | `DATACENTER_TELEMETRY_VERIFY` | `+15.00%` | `100.0%` | `+4.98 -> +8.84` |
| **`2338`** | `URL_SAFE` | `+32.50%` | `100.0%` | `+4.85 -> +8.78` |
| **`2339`** | `DOCUMENT_AUTHENTICITY` | `+38.75%` | `100.0%` | `+3.92 -> +7.64` |
| **`2340`** | `SECURITY_REVIEW` | `+51.88%` | `100.0%` | `+3.60 -> +7.81` |
| **`2341`** | `EMAIL_SECURITY` | `+47.50%` | `100.0%` | `+6.49 -> +6.78` |
| **`2342`** | `PORT_SCAN_AUDIT` | `+27.50%` | `100.0%` | `+2.93 -> +9.32` |
| **`2343`** | `CODE_GENERATION` | `+25.00%` | `87.5%` | `+2.14 -> +8.93` |
| **`2344`** | `CARRIER_SERVICEABILITY` | `+13.75%` | `100.0%` | `+4.48 -> +8.54` |
| **`2345`** | `TEXT_AUTHENTICITY_CHECK` | `+31.88%` | `100.0%` | `+4.62 -> +8.53` |

- **Additional Series**:
  - **Wave 5 / `wave5r2` Public-Benchmark Adapters** (`#1955`, `#2210–#2214`, `#2297`): Open-licensed academic benchmarks (VitaminC, RAID, Enron + UCI SMS, BLiMP, AG News / DBpedia-14; Model Cards in [`adapters/wave5/`](adapters/wave5/)).
  - **Full `v6_natural` Roster (`#2229–#2345`)**: All `56` shipped `.safetensors` files with Ethereum Keccak-256 hashes and Sepolia tx receipts are indexed in [`adapters/registered-adapters.json`](adapters/registered-adapters.json) and verified live by `python3 verify.py --judge`.

---

## Track 03 — Evaluation Pool (`10,638` Live Eligible/Admitted · `142/142` Canonical Intents)

- **100% Catalog Breadth + Scale**: **`10,638` active (`eligible + admitted`) rows across all `142/142` canonical intents** (`24,994` total submitted, `13,297` graduating in `quarantine`, `1,049` rejected = `4.20%` lifetime reject rate) — **`#1` in catalog breadth and `#3` in active volume network-wide**, with **`10,605+` `EVAL` entries synced on Anjoman** (hourly sync via Oracle Phoenix systemd timer) and `35` keyless `truth_source` YAMLs.
- **Waves 11–14b Multi-Source Public-API Scale (`2026-12-27` – `2026-12-29`)**: Scaled strictly public-API-grounded preference pairs (PubChem, ESPN, Open-Meteo, GLEIF, DeFiLlama, Frankfurter, NIST/NVD, RFC/ISO/OWASP standards) with `50/50` length parity (`49.65–50.11%`), `0.00%` `chosen == truth` verbatim rate, strict class balance, and `material_check` completeness — including `3,801` zero-rejection Wave 14b multi-source rows.
- **Curated Primary Set ([`track3/CURATED-CLAIM.md`](track3/CURATED-CLAIM.md))**: **`10,136` active rows** (`Waves 4–14b`, excluding `502` Day-1 legacy rows), including **`8,037` Waves 7–14b core rows**.
- **Zero Raw-Text Leakage**: Only non-raw `row_hash` inventories, aggregate provenance domains, and per-wave lexical statistics are published in [`track3/curated_claim.json`](track3/curated_claim.json), [`track3/inventory.json`](track3/inventory.json), [`track3/PROVENANCE.md`](track3/PROVENANCE.md), and [`track3/shortcut_audit.json`](track3/shortcut_audit.json).

---

## Telegraph MCP Consumption Evidence (`6` Distinct UTC Dates)

Redacted transcripts from `@telegraphprotocol/telegraph-protocol-mcp@latest` (`v2.4.4`, Sepolia wallet-escrow mode, `$10` test USDC escrow tx `0xd9c34027d6816d909c24860bf8955c05130241d03f3f72a005ca7378a789b5f5`):

- [`mcp-evidence/2026-12-20-utc-mcp-wallet.json`](mcp-evidence/2026-12-20-utc-mcp-wallet.json) — Discovery, ranking, 5 paid `telegraph_ask` queries, and account reconciliation (`9/9`).
- [`mcp-evidence/2026-12-21-utc-mcp-wallet.json`](mcp-evidence/2026-12-21-utc-mcp-wallet.json) — 3 ranked `telegraph_ask` + 3 direct `telegraph_ask_miner` calls (`6597`, `6599`, `6604`) (`9/9`).
- [`mcp-evidence/2026-12-22-utc-mcp-wallet.json`](mcp-evidence/2026-12-22-utc-mcp-wallet.json) — MCP `v2.4.4` ranked queries + direct calls (`6739`, `6808`, `6805`) (`9/9`).
- [`mcp-evidence/2026-12-24-utc-mcp-wallet.json`](mcp-evidence/2026-12-24-utc-mcp-wallet.json) — MCP `v2.4.4` ranked queries + direct Wave 4 miner calls (`air-quality`, `chem-pubchem`) (`8/9`, `CLEAN`).
- [`mcp-evidence/2026-12-27-utc-mcp-wallet.json`](mcp-evidence/2026-12-27-utc-mcp-wallet.json) — MCP `v2.4.4` live fleet discovery, ranked queries (`#6601`), direct Omni router calls (`#7158`, `#7159`), and escrow reconciliation (`8/9`, `CLEAN`).
- [`mcp-evidence/2026-12-29-utc-mcp-wallet.json`](mcp-evidence/2026-12-29-utc-mcp-wallet.json) — MCP `v2.4.4` full-fleet discovery, 3 paid ranked `telegraph_ask` queries (`CRYPTO_PRICE_USD`, `FX_NOW_EUR`, `CVE_LOOKUP_CVSS`), 3 paid direct `telegraph_ask_miner` calls (`bc-s2p2-omni-eval`, `bc-s2p2-depsdev-sec`, `bc-s2p2-stock-yahoo`), and escrow balance reconciliation (`9/9 PASS`, `CLEAN`).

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
curl -s https://devnode.telegraphprotocol.com/api/wasm/1955
```

---

*Cross-track isolation, blind-OOD gating, and dataset audit details are documented in [`INTEGRITY.md`](INTEGRITY.md).*
