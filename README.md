# Telegraph Protocol — Season II Part 2 (`boowenchen`)

Unified open-source submission for **Telegraph Protocol Season II · Part 2** on Ethereum Sepolia (`chainId: 11155111`).

- **Team / Submitter Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **GitHub**: [`boowenchen`](https://github.com/boowenchen)
- **Live Miner Edge Runtime**: `https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev`
- **License**: Apache-2.0

---

## Track 01 — Miners / Providers (35 Independent Public-API Miners)

35 distinct zero-key authoritative public-API miners deployed on Cloudflare Workers covering Missions 11, 12, 14, 16, 17, and 18.
Every YAML in `miners/` was validated against `POST https://backend.telegraphprotocol.com/registrations/validate` (`35/35 valid=true, HTTP 200, success=true`) and every route returns live structured JSON matching Telegraph's canonical `intent-specs.json` units and enums.

| Slug | Canonical Intents | Endpoint | YAML SHA-256 |
| --- | --- | --- | --- |
| `bc-s2p2-fx-frankfurter` | `FX_NOW_EUR, FX_NOW_CAD, FX_NOW_SEK, CURRENCY_EXCHANGE_CONVERT` | `/m/fx-frankfurter` | `0xa265e39007e5...` |
| `bc-s2p2-fx-erapi` | `FX_NOW_EUR, FX_NOW_CAD, FX_NOW_SEK, CURRENCY_EXCHANGE_CONVERT` | `/m/fx-erapi` | `0xd5f63d039f39...` |
| `bc-s2p2-crypto-coinbase` | `CRYPTO_PRICE_USD` | `/m/crypto-coinbase` | `0xc420e8bfb325...` |
| `bc-s2p2-crypto-kraken` | `CRYPTO_PRICE_USD` | `/m/crypto-kraken` | `0x405e2bfe51f0...` |
| `bc-s2p2-crypto-binanceus` | `CRYPTO_PRICE_USD` | `/m/crypto-binanceus` | `0xa50d9e7e0cbd...` |
| `bc-s2p2-weather-openmeteo` | `WEATHER_CHECK_TEMPERATURE, WEATHER_FORECAST_GENERAL` | `/m/weather-openmeteo` | `0x9631bc2f4e09...` |
| `bc-s2p2-weather-era5` | `WEATHER_FORECAST_VERIFY_GENERAL` | `/m/weather-era5` | `0xe24dd3b0db21...` |
| `bc-s2p2-defillama-tvl` | `TVL_LOOKUP_GENERAL` | `/m/defillama-tvl` | `0x3ea9644b21a9...` |
| `bc-s2p2-defillama-yields` | `CRYPTO_YIELD_RATE_GENERAL` | `/m/defillama-yields` | `0xba65ee6bae84...` |
| `bc-s2p2-token-holders` | `TOKEN_HOLDER_COUNT_GENERAL` | `/m/goplus-holders` | `0x055630ce409b...` |
| `bc-s2p2-honeypot-fraud` | `FRAUD_DETECTION_GENERAL` | `/m/honeypot-fraud` | `0x221b50383d73...` |
| `bc-s2p2-evm-gas` | `GAS_PRICE_GENERAL` | `/m/evm-gas` | `0xc1bf140e69eb...` |
| `bc-s2p2-btc-hashprice` | `MINING_HASHPRICE_VERIFY_GENERAL` | `/m/btc-hashprice` | `0xd8f318641435...` |
| `bc-s2p2-evm-tx` | `ONCHAIN_TX_LOOKUP_GENERAL` | `/m/evm-tx` | `0x2d492a50dcf6...` |
| `bc-s2p2-btc-blockstream` | `WALLET_BALANCE_CHECK_GENERAL` | `/m/btc-blockstream` | `0x372682b80c8e...` |
| `bc-s2p2-evm-balance` | `WALLET_BALANCE_CHECK_GENERAL, ONCHAIN_METRIC_VERIFY_GENERAL` | `/m/evm-balance` | `0x34d28c62e475...` |
| `bc-s2p2-erc20-supply` | `TOKEN_TOTAL_SUPPLY_VERIFY_GENERAL` | `/m/erc20-supply` | `0x72365f4e4172...` |
| `bc-s2p2-cve-nvd` | `CVE_LOOKUP_CVSS, VULNERABILITY_TRIAGE_GENERAL` | `/m/cve-github` | `0x2a0fdeeedd49...` |
| `bc-s2p2-vuln-osv` | `VULNERABILITY_TRIAGE_GENERAL` | `/m/vuln-osv` | `0x693458c1e1ae...` |
| `bc-s2p2-scholar-openalex` | `ACADEMIC_SEARCH_GENERAL` | `/m/scholar-openalex` | `0x6b04c13fbc4d...` |
| `bc-s2p2-scholar-crossref` | `ACADEMIC_SEARCH_GENERAL` | `/m/scholar-crossref` | `0xcb7b59847c76...` |
| `bc-s2p2-biomed-pubmed` | `ACADEMIC_SEARCH_GENERAL, RESEARCH_QUERY_GENERAL` | `/m/biomed-pubmed` | `0xc095ca705507...` |
| `bc-s2p2-trials-ctgov` | `RESEARCH_QUERY_GENERAL` | `/m/trials-ctgov` | `0x134725e7023b...` |
| `bc-s2p2-fda-openfda` | `FACT_CHECK_GENERAL, RESEARCH_QUERY_GENERAL` | `/m/fda-openfda` | `0x081ba6ebe11a...` |
| `bc-s2p2-chem-pubchem` | `RESEARCH_QUERY_GENERAL, FACT_CHECK_GENERAL` | `/m/chem-pubchem` | `0xb03f4c839ba2...` |
| `bc-s2p2-corp-gleif` | `CORPORATE_REGISTRY_LOOKUP_GENERAL` | `/m/corp-gleif` | `0x86492d97e14b...` |
| `bc-s2p2-sec-edgar` | `REGULATORY_FILING_MONITOR_GENERAL` | `/m/sec-edgar` | `0x83b1a73ecd48...` |
| `bc-s2p2-macro-worldbank` | `MACRO_ECONOMIC_INDICATOR_GENERAL` | `/m/macro-worldbank` | `0x0732a8507074...` |
| `bc-s2p2-rates-ustreasury` | `LOAN_INTEREST_RATE_QUOTE_GENERAL` | `/m/rates-ustreasury` | `0x4892815d47a2...` |
| `bc-s2p2-sensor-usgs` | `SENSOR_TELEMETRY_VERIFY_GENERAL` | `/m/sensor-usgs` | `0xc6da336df303...` |
| `bc-s2p2-dns-google` | `DNS_RECORD_LOOKUP_GENERAL, EMAIL_SECURITY_GENERAL` | `/m/dns-google` | `0xe4c6d7764f44...` |
| `bc-s2p2-geo-geojs` | `IP_GEOLOCATION_GENERAL` | `/m/geo-ipwho` | `0xb17f76e430fe...` |
| `bc-s2p2-route-osrm` | `ROUTE_ETA_GENERAL` | `/m/route-osrm` | `0x5d6e5d8320c9...` |
| `bc-s2p2-wiki-factcheck` | `FACT_CHECK_GENERAL` | `/m/wiki-factcheck` | `0x9486eeba38fc...` |
| `bc-s2p2-invoice-reconcile` | `INVOICE_LEDGER_RECONCILE_GENERAL` | `/m/invoice-reconcile` | `0xae5ea618bf3b...` |

### Reproduce / Smoke-Test Any Miner
```bash
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/health"
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/btc-hashprice?block_height=870000"
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/route-osrm?origin=New%20York&destination=Boston"
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/cve-github?cve_id=CVE-2021-44228"
```

---

## Track 02 — Evaluator Adapters (`lora-v2`, MiniCheck 512-Token)

Reproducible LoRA-v2 training (`rank=8, alpha=16, max_tokens=512`), export, and `adapterbuild lora --score` bit-exact verification pipeline targeting 6 `judgment` intent families:
- `ROUTE_ETA`
- `MINING_HASHPRICE_VERIFY`
- `VULNERABILITY_TRIAGE`
- `INVOICE_LEDGER_RECONCILE`
- `CODE_PATCH_VERIFY`
- `SECURITY_REVIEW`

All 6 datasets pass `python -m float_runtime.train_adapter --check-data` (`100%` unique negatives, `50.0%` length balance, `0.0%` held-out leakage, `35–55%` BoW surface probe). See `track2/build_datasets.py` and `track2/train_pipeline.sh`. Base foundation weights are pinned to SHA-256 `ec915083f2861de46875bfafee1a9c93070d81d71a91cb22689a4adb4705b726` and never redistributed here.

---

## Track 03 — Evaluation Pool Material (502 Admitted Rows Across 42 Intents)

Live devnode readback (no raw prompts, truth, chosen, or rejected strings are ever published):
- **Total submitted**: `508`
- **Admitted**: `502` (`<0.6%` rejected)
- **Distinct canonical intents covered**: `42` (including unlocking `<3`-submitter pools `CREDIT_SCORE_VERIFY_GENERAL` and `EMBEDDING_GENERATION_GENERAL`, plus keyless `truth_source` YAMLs)
- **Non-raw verification inventory**: [`track3/inventory.json`](track3/inventory.json)

Verify live directly from devnode:
```bash
curl -s "https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B&limit=1000"
```

---

## Telegraph MCP & Live Consumption Evidence

Redacted logs from `@telegraphprotocol/telegraph-protocol-mcp@latest` (`v2.4.3`) and live Telegraph Engine routed queries are stored in `mcp-evidence/` (zero API keys or private keys included).
