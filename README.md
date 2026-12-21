# Telegraph Protocol — Season II Part 2 (`boowenchen`)

Unified open-source submission for **Telegraph Protocol Season II · Part 2** on Ethereum Sepolia (`chainId: 11155111`).

- **Team / Submitter Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **GitHub**: [`boowenchen`](https://github.com/boowenchen)
- **Live Miner Edge Runtime**: `https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev`
- **License**: Apache-2.0

---

## Track 01 — Miners / Providers (35 Registered On-Chain: `id=6597–6631`)

35 distinct zero-key public-API miners deployed on Cloudflare Workers covering Missions 01, 11, 12, 14, 16, 17, and 18.
All 35 YAMLs passed `POST https://backend.telegraphprotocol.com/registrations/validate` (`35/35 valid=true, HTTP 200, success=true`) and are registered on Ethereum Sepolia Diamond (`0x72a70e949362670Bf8bceAd24eFC5b8f950aa08b`). Full receipts: [`miners/registered-miners.json`](miners/registered-miners.json).

| Reg ID | Slug | Canonical Intents | Sepolia Tx |
| --- | --- | --- | --- |
| `6597` | `bc-s2p2-fx-frankfurter` | `FX_NOW_EUR, FX_NOW_CAD, FX_NOW_SEK, CURRENCY_EXCHANGE_CONVERT` | `0x7680e21b4d82...` |
| `6598` | `bc-s2p2-fx-erapi` | `FX_NOW_EUR, FX_NOW_CAD, FX_NOW_SEK, CURRENCY_EXCHANGE_CONVERT` | `0x097fe38af745...` |
| `6599` | `bc-s2p2-crypto-coinbase` | `CRYPTO_PRICE_USD` | `0x40f6caa49f17...` |
| `6600` | `bc-s2p2-crypto-kraken` | `CRYPTO_PRICE_USD` | `0x727dd02da2ef...` |
| `6601` | `bc-s2p2-crypto-binanceus` | `CRYPTO_PRICE_USD` | `0xe568c932bc9d...` |
| `6602` | `bc-s2p2-weather-openmeteo` | `WEATHER_CHECK_TEMPERATURE, WEATHER_FORECAST_GENERAL` | `0xbb0d4253e58f...` |
| `6603` | `bc-s2p2-weather-era5` | `WEATHER_FORECAST_VERIFY_GENERAL` | `0x5801c57b01b6...` |
| `6604` | `bc-s2p2-defillama-tvl` | `TVL_LOOKUP_GENERAL` | `0x68e412cd6a9d...` |
| `6605` | `bc-s2p2-defillama-yields` | `CRYPTO_YIELD_RATE_GENERAL` | `0xc3f1b8e916e7...` |
| `6606` | `bc-s2p2-token-holders` | `TOKEN_HOLDER_COUNT_GENERAL` | `0x3191d120815d...` |
| `6607` | `bc-s2p2-honeypot-fraud` | `FRAUD_DETECTION_GENERAL` | `0x8afd797d64a8...` |
| `6608` | `bc-s2p2-evm-gas` | `GAS_PRICE_GENERAL` | `0xda9f47db2de9...` |
| `6609` | `bc-s2p2-btc-hashprice` | `MINING_HASHPRICE_VERIFY_GENERAL` | `0xf7a6cc7c027e...` |
| `6610` | `bc-s2p2-evm-tx` | `ONCHAIN_TX_LOOKUP_GENERAL` | `0x26cd847daa2b...` |
| `6611` | `bc-s2p2-btc-blockstream` | `WALLET_BALANCE_CHECK_GENERAL` | `0x6f783b08c4a7...` |
| `6612` | `bc-s2p2-evm-balance` | `ONCHAIN_METRIC_VERIFY_GENERAL` | `0xfee2753170a4...` |
| `6613` | `bc-s2p2-erc20-supply` | `TOKEN_TOTAL_SUPPLY_VERIFY_GENERAL` | `0xaad3ad986656...` |
| `6614` | `bc-s2p2-cve-nvd` | `CVE_LOOKUP_CVSS, VULNERABILITY_TRIAGE_GENERAL` | `0xec28e72b74ff...` |
| `6615` | `bc-s2p2-vuln-osv` | `VULNERABILITY_TRIAGE_GENERAL` | `0x273d10e7ea41...` |
| `6616` | `bc-s2p2-scholar-openalex` | `ACADEMIC_SEARCH_GENERAL` | `0x3e696ccacb97...` |
| `6617` | `bc-s2p2-scholar-crossref` | `ACADEMIC_SEARCH_GENERAL` | `0x64f6c349cce3...` |
| `6618` | `bc-s2p2-biomed-pubmed` | `ACADEMIC_SEARCH_GENERAL, RESEARCH_QUERY_GENERAL` | `0xa9c8abdfe7bc...` |
| `6619` | `bc-s2p2-trials-ctgov` | `RESEARCH_QUERY_GENERAL` | `0x904de1bb7846...` |
| `6620` | `bc-s2p2-fda-openfda` | `FACT_CHECK_GENERAL, RESEARCH_QUERY_GENERAL` | `0x7efd6e3b0e07...` |
| `6621` | `bc-s2p2-chem-pubchem` | `RESEARCH_QUERY_GENERAL` | `0x7fd95af7c8e0...` |
| `6622` | `bc-s2p2-corp-gleif` | `CORPORATE_REGISTRY_LOOKUP_GENERAL` | `0x5ccc536c520a...` |
| `6623` | `bc-s2p2-sec-edgar` | `REGULATORY_FILING_MONITOR_GENERAL` | `0xa21e4845b205...` |
| `6624` | `bc-s2p2-macro-worldbank` | `MACRO_ECONOMIC_INDICATOR_GENERAL` | `0x132f18ead0b6...` |
| `6625` | `bc-s2p2-rates-ustreasury` | `LOAN_INTEREST_RATE_QUOTE_GENERAL` | `0x57899599a898...` |
| `6626` | `bc-s2p2-sensor-usgs` | `SENSOR_TELEMETRY_VERIFY_GENERAL` | `0x7f3c7e9f1334...` |
| `6627` | `bc-s2p2-dns-google` | `DNS_RECORD_LOOKUP_GENERAL, EMAIL_SECURITY_GENERAL` | `0x4528367b9285...` |
| `6628` | `bc-s2p2-geo-geojs` | `IP_GEOLOCATION_GENERAL` | `0x9e218e514261...` |
| `6629` | `bc-s2p2-route-osrm` | `ROUTE_ETA_GENERAL` | `0x121280264f43...` |
| `6630` | `bc-s2p2-wiki-factcheck` | `FACT_CHECK_GENERAL` | `0xf91b991b487d...` |
| `6631` | `bc-s2p2-invoice-reconcile` | `INVOICE_LEDGER_RECONCILE_GENERAL` | `0xbf8feb0d808d...` |

---

## Track 02 — Evaluator Adapters (14 Registered On-Chain: `id=1762–1767, 1824–1827, 1835–1838`)

14 LoRA-v2 adapters (pinned foundation `ec915083f2861de46875bfafee1a9c93070d81d71a91cb22689a4adb4705b726`, `max_tokens=512`), trained on RTX 3060 Ti with symmetric shortcut-free `--check-data`-passing datasets (Wave 1–2 `rank=8, alpha=16`; Wave 3 gentle-calibration `rank=4, alpha=8, lr=2e-5, epochs=1` targeting 4 zero-champion families), bit-exact verified via live `adapterexec`, served behind chunked RFC-8259 keepalive HTTPS, and registered on Ethereum Sepolia (`registerWasm`). Full receipts: [`adapters/registered-adapters.json`](adapters/registered-adapters.json).

| Intent Family | Reg ID | Ethereum Keccak-256 | Size (bytes) | Sepolia Tx |
| --- | --- | --- | --- | --- |
| `ROUTE_ETA` | `1762` | `0x838ac25b537f...` | `3162920` | `0xedd18697627a...` |
| `MINING_HASHPRICE_VERIFY` | `1763` | `0x819fbe551074...` | `3162936` | `0x0a8736e211bf...` |
| `VULNERABILITY_TRIAGE` | `1764` | `0x44dbd7808d60...` | `3162928` | `0x174c70ee1519...` |
| `INVOICE_LEDGER_RECONCILE` | `1765` | `0x2abefe622b06...` | `3162936` | `0x9faaeb4dbb63...` |
| `CODE_PATCH_VERIFY` | `1766` | `0x1b5bdd9ec489...` | `3162928` | `0xd1d5fb97b36a...` |
| `SECURITY_REVIEW` | `1767` | `0xcb5274c699a4...` | `3162928` | `0x11b0b3c34a3f...` |
| `PLAGIARISM_DETECTION` | `1824` | `0x27bd5c0a7d3e...` | `3162928` | `0x81e441377647...` |
| `IMAGE_CAPTIONING` | `1825` | `0x321fc11f7978...` | `3162928` | `0x5c59c0b89c9c...` |
| `CODE_GENERATION` | `1826` | `0x03ce92b9eb29...` | `3162928` | `0xe0d176a0761a...` |
| `LOAN_INTEREST_RATE_QUOTE` | `1827` | `0xc4a650abb90b...` | `3162936` | `0x135309f971d5...` |
| `PORT_SCAN_AUDIT` | `1835` | `0x537bbd3f245a...` | `1589992` | `0xe31bdce61042...` |
| `FARE_RULE_VERIFY` | `1836` | `0x51967b1a9f6d...` | `1589992` | `0xe0e501d9b4d3...` |
| `WEATHER_FORECAST_VERIFY` | `1837` | `0x9c4b64187c7a...` | `1590000` | `0x18e337a1e06f...` |
| `EVENT_OUTCOME_RESOLUTION` | `1838` | `0xf3c705d255aa...` | `1590000` | `0x93b73a4a011a...` |

---

## Track 03 — Evaluation Pool Material (502 Eligible Across 39 Canonical Intents)

- **Total submitted**: `508` (`502` `eligible`, `3` `rejected`, `3` `superseded` — `0.59%` rejection rate)
- **Distinct canonical intents with eligible rows**: `39` (including unlocking `<3`-submitter pools `CREDIT_SCORE_VERIFY_GENERAL` and `EMBEDDING_GENERATION_GENERAL` plus keyless `truth_source` YAMLs)
- **Non-raw inventory**: [`track3/inventory.json`](track3/inventory.json) (live readback from `devnode.telegraphprotocol.com`; zero raw prompts, truth, chosen, or rejected fields published)

---

## Telegraph MCP & Live Consumption Evidence

Redacted logs from `@telegraphprotocol/telegraph-protocol-mcp@latest` (`v2.4.3`, wallet-escrow mode funded via `$10` Sepolia test USDC escrow tx `0xd9c34027d6816d909c24860bf8955c05130241d03f3f72a005ca7378a789b5f5`), spanning **2 distinct UTC dates**:

- **Day 1 (`2026-12-20 UTC`)**: [`mcp-evidence/2026-12-20-utc-mcp-wallet.json`](mcp-evidence/2026-12-20-utc-mcp-wallet.json) — 9/9 tool calls succeeded (`telegraph_account` before/after reconciliation, `telegraph_find_intents`, `telegraph_ranking`, and 5 paid ranked `telegraph_ask` queries across 5 distinct intents).
- **Day 2 (`2026-12-21 UTC`)**: [`mcp-evidence/2026-12-21-utc-mcp-wallet.json`](mcp-evidence/2026-12-21-utc-mcp-wallet.json) — 9/9 tool calls succeeded (`telegraph_account` before/after reconciliation, `telegraph_find_miners` listing 14 active `bc-s2p2-*` miners, 3 paid ranked `telegraph_ask` queries, and 3 direct paid `telegraph_ask_miner` queries hitting `6597` `FX_NOW_EUR`, `6599` `CRYPTO_PRICE_USD`, and `6604` `TVL_LOOKUP_GENERAL`).

---

## Reproducibility & Verification

```bash
# 1. Health & live smoke-check of the Cloudflare Workers edge runtime (36/36 HTTP 200)
curl -s https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/health
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/fx-frankfurter?from=USD&to=EUR&amount=100"

# 2. Verify live on-chain Miner & Adapter status on Devnode
curl -s https://devnode.telegraphprotocol.com/api/miners/6597
curl -s https://devnode.telegraphprotocol.com/api/adapters/1762

# 3. Verify live Eval Pool eligible row count (non-raw)
curl -s "https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B&limit=1000"

# 4. Reproduce Track 02 LoRA-v2 datasets & training pipeline (requires telegraph-wasm-baseline + pinned foundation ec915083...)
python3 track2/build_datasets.py
bash track2/train_pipeline.sh
```
