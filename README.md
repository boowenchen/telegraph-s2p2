# Telegraph Protocol — Season II Part 2 (`boowenchen`)

Unified, end-to-end verifiable open-source submission spanning **Track 01 (Miners)**, **Track 02 (Evaluator Adapters)**, and **Track 03 (Evaluation Pool Material)** for **Telegraph Protocol Season II · Part 2** on Ethereum Sepolia (`chainId: 11155111`).

- **Submitter Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **GitHub / Discord**: [`boowenchen`](https://github.com/boowenchen)
- **Live Miner Edge Runtime (88 routes + `/health`)**: `https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev`
- **Track 02 Permanent Evaluator Endpoint**: `https://t2.sidecoo.com/health` (`adapterexec` deterministic runtime)
- **Judge Quick-Start Guide**: [`JUDGE.md`](JUDGE.md) (`python3 verify.py --judge` — 3-minute zero-key full audit)
- **Demo Walkthrough (`v2.0-demo`)**: [`v2.0-demo` Release](https://github.com/boowenchen/telegraph-s2p2/releases/tag/v2.0-demo) ([`DEMO.md`](DEMO.md))
- **One-Command Zero-Dependency Verification**: `python3 verify.py` / `python3 verify.py --judge`
- **License**: Apache-2.0

---

## Judging Rubric -> Verifiable Evidence Map

| Judging Criterion (Weight) | Direct Evidence File / Live Verification Command |
| --- | --- |
| **One-Command End-to-End Verification** | [`verify.py`](verify.py) + [`JUDGE.md`](JUDGE.md) (`python3 verify.py --judge` — zero pip installs, zero API keys; verifies all 3 tracks live against `devnode.telegraphprotocol.com`, Cloudflare Workers edge, and `t2.sidecoo.com`) |
| **Track 01 · Breadth & Distinct Public APIs (40%)** | **89 registered zero-key public-API & deterministic Miners** (`#6597–#6631, #6739–#6750, #6799–#6810, #6885–#6892, #7093–#7114`, **0 disqualified**, `88` distinct edge routes, verbatim `question/query/prompt` + `verdict/reason/confidence` schema, peak Epoch 261 **#6 / 282** with `0.825` non-zero mean): [`miners/`](miners/), [`miners/registered-miners.json`](miners/registered-miners.json), [`worker/index.js`](worker/index.js) |
| **Track 01 · Reliability, Latency & Honest Failure Handling (20%)** | **89/89** edge routes (`88` miners + `/health`) + **25/25 regression suite PASS** + parallel `Promise.any` multi-upstream failovers, strict `HTTP 400` on missing inputs, truthful `False`/`Unverified` fact-checking, and dated uptime proof: [`evidence/uptime-2026-12-22.json`](evidence/uptime-2026-12-22.json) |
| **Track 01 · Live Consumption & MCP (10% + Mandatory)** | **4 distinct UTC dates** (`2026-12-20`, `2026-12-21`, `2026-12-22`, `2026-12-24 UTC`) redacted wallet-escrow transcripts (`@telegraphprotocol/telegraph-protocol-mcp@latest` `v2.4.4`, `$10` Sepolia test USDC escrow): [`mcp-evidence/`](mcp-evidence/) |
| **Track 02 · Live On-Chain Champion & Permanent-Endpoint Fleet (40%)** | **Live On-Chain Champion `#1825 IMAGE_CAPTIONING` (`22/27 = 81.48%`, dethroned incumbent!)** + **25 live permanent-endpoint challengers on `https://t2.sidecoo.com`** (6 pending Wave 5 public-benchmark adapters `#1955–#1978`, 6 permanent verified PK/no-champ challengers `#2072–#2077`, 4 pre-trained `NO_CHAMP` adapters `#2078–#2081`, and 9 Stage 2B gentle official PEFT `#1825`-recipe adapters `#2082–#2090` targeting no-champion & soft-champion families): [`track2/WAVE5-REPORT.md`](track2/WAVE5-REPORT.md) |
| **Track 02 · Reproducibility & Foundation Hygiene (15%)** | Pinned foundation `ec915083f2861de46875bfafee1a9c93070d81d71a91cb22689a4adb4705b726` (never redistributed); full training, benchmark & audit code [`track2/train_wave5_lora.py`](track2/train_wave5_lora.py), [`track2/wave5_dataset_audit.json`](track2/wave5_dataset_audit.json), per-adapter Model Cards in [`adapters/wave5/`](adapters/wave5/) |
| **Track 03 · Coverage, Quality & Provenance (40% + 40%)** | **`4,649` pure `eligible` rows across 100% of the active catalog (`137/137` distinct canonical intents)** with **32 keyless `truth_source` YAMLs**, whole-corpus `ref-overlap` neutralized to **`45.18%`** (below 50% random chance), `chosen == truth` **`0.50%`**, and `0` raw prompt leaks: [`track3/inventory.json`](track3/inventory.json) + [`track3/PROVENANCE.md`](track3/PROVENANCE.md) + [`track3/shortcut_audit.json`](track3/shortcut_audit.json) |
| **Cross-Track Anti-Contamination & Integrity (20%)** | Zero Track 03 reuse in Track 02 Wave 5; automated cross-track dedup, fail-closed negative-result reporting, and shortcut audits: [`INTEGRITY.md`](INTEGRITY.md) |

---

## Track 01 — Miners / Providers (89 Registered On-Chain: `id=6597–6631, 6739–6750, 6799–6810, 6885–6892, 7093–7114`)

89 distinct zero-key authoritative public-API and deterministic verification miners deployed on Cloudflare Workers (`worker/index.js`, `89/89` live smoke routes + `25/25` regression tests passing), priced at the `$0.01` test USDC floor with global fetch timeouts, parallel multi-upstream failovers, full `output_schema` + `verdict/reason/confidence` support, and strict `HTTP 400` / truthful `Unverified` error handling. Wave 5 (`#7093–#7114`) expands coverage into 22 low-competition blue-ocean intents (ISO 7812 Luhn/IBAN/ABA payment verification, SWC smart contract security auditing, ASHRAE datacenter telemetry, carrier tariff & DIM-weight serviceability, FICO/DTI credit verification, SKU ATP inventory, WMS cycle-count auditing, live HTTP uptime/API probes, return policy, and delivery-window SLA verification). Full receipts: [`miners/registered-miners.json`](miners/registered-miners.json).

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
| `6612` | `bc-s2p2-evm-balance` | `WALLET_BALANCE_CHECK_GENERAL, ONCHAIN_METRIC_VERIFY_GENERAL` | `0xfee2753170a4...` |
| `6613` | `bc-s2p2-erc20-supply` | `TOKEN_TOTAL_SUPPLY_VERIFY_GENERAL` | `0xaad3ad986656...` |
| `6614` | `bc-s2p2-cve-nvd` | `CVE_LOOKUP_CVSS, VULNERABILITY_TRIAGE_GENERAL` | `0xec28e72b74ff...` |
| `6615` | `bc-s2p2-vuln-osv` | `VULNERABILITY_TRIAGE_GENERAL` | `0x273d10e7ea41...` |
| `6616` | `bc-s2p2-scholar-openalex` | `ACADEMIC_SEARCH_GENERAL` | `0x3e696ccacb97...` |
| `6617` | `bc-s2p2-scholar-crossref` | `ACADEMIC_SEARCH_GENERAL` | `0x64f6c349cce3...` |
| `6618` | `bc-s2p2-biomed-pubmed` | `ACADEMIC_SEARCH_GENERAL, RESEARCH_QUERY_GENERAL` | `0xa9c8abdfe7bc...` |
| `6619` | `bc-s2p2-trials-ctgov` | `RESEARCH_QUERY_GENERAL` | `0x904de1bb7846...` |
| `6620` | `bc-s2p2-fda-openfda` | `RESEARCH_QUERY_GENERAL` | `0x7efd6e3b0e07...` |
| `6621` | `bc-s2p2-chem-pubchem` | `RESEARCH_QUERY_GENERAL, FACT_CHECK_GENERAL` | `0x7fd95af7c8e0...` |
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
| `6739` | `bc-s2p2-stock-yahoo` | `STOCK_PRICE_US_EQUITY` | `0x9cc3bc927be7...` |
| `6740` | `bc-s2p2-ssl-crtsh` | `SSL_VERIFICATION_CERT` | `0x721f8887d4e8...` |
| `6741` | `bc-s2p2-vies-vat` | `VENDOR_VERIFY_GENERAL` | `0x5e72c54320fd...` |
| `6742` | `bc-s2p2-fedreg-rules` | `REGULATORY_FILING_MONITOR_GENERAL` | `0x359df97e0880...` |
| `6743` | `bc-s2p2-arxiv-preprints` | `ACADEMIC_SEARCH_GENERAL` | `0x439b18d364de...` |
| `6744` | `bc-s2p2-gecko-dex` | `LIQUIDITY_DEPTH_VERIFY_GENERAL` | `0x5158b392000e...` |
| `6745` | `bc-s2p2-urlhaus-phish` | `URL_SCAN_VERDICT` | `0x0d4d0b70ec46...` |
| `6746` | `bc-s2p2-threat-feodo` | `THREAT_INTELLIGENCE_INDICATOR` | `0xf1f8de8fae00...` |
| `6747` | `bc-s2p2-who-health` | `RESEARCH_QUERY_GENERAL` | `0xa505292692d9...` |
| `6748` | `bc-s2p2-news-hn` | `NEWS_HEADLINES_GENERAL` | `0x0530c996de14...` |
| `6749` | `bc-s2p2-news-gdelt` | `NEWS_SEARCH_GENERAL` | `0xa1993a409e78...` |
| `6750` | `bc-s2p2-reserves-defillama` | `ASSET_RESERVE_ATTESTATION_GENERAL` | `0x60c33384a8c5...` |
| `6799` | `bc-s2p2-sanctions-un` | `SANCTIONS_SCREENING_MATCH_GENERAL` | `0x85a948b2159c...` |
| `6800` | `bc-s2p2-malware-cymru` | `MALWARE_DETECTION_HASH` | `0x7f2d53a53ef0...` |
| `6801` | `bc-s2p2-beacon-val` | `VALIDATOR_PERFORMANCE_VERIFY_GENERAL` | `0xa9c0504e590a...` |
| `6802` | `bc-s2p2-grid-energycharts` | `GRID_POWER_PRICE_GENERAL` | `0x77964d6bb8de...` |
| `6803` | `bc-s2p2-goplus-addr` | `FRAUD_RISK_GENERAL` | `0x7bf429e9c03d...` |
| `6804` | `bc-s2p2-email-dmarc` | `EMAIL_SECURITY_GENERAL` | `0x29f29a4307f4...` |
| `6805` | `bc-s2p2-depsdev-sec` | `SECURITY_REVIEW_GENERAL` | `0x488c6183f924...` |
| `6806` | `bc-s2p2-code-review` | `CODE_REVIEW_GENERAL` | `0x41b3587711cc...` |
| `6807` | `bc-s2p2-rdap-domain` | `DNS_RECORD_LOOKUP_GENERAL` | `0x30c4aa66cce5...` |
| `6808` | `bc-s2p2-crypto-okx` | `CRYPTO_PRICE_USD` | `0x94095b1c01d4...` |
| `6809` | `bc-s2p2-crypto-bybit` | `CRYPTO_PRICE_USD` | `0xe964dd3b4f3f...` |
| `6810` | `bc-s2p2-cve-circl` | `VULNERABILITY_TRIAGE_GENERAL` | `0x258844ed91bc...` |
| `6885` | `bc-s2p2-telegraph-docs` | `TELEGRAPH_KNOWLEDGE_GENERAL` | `0xc824c30cf54f...` |
| `6886` | `bc-s2p2-air-quality` | `AIR_QUALITY_INDEX_GENERAL` | `0xc8e1dfa44f07...` |
| `6887` | `bc-s2p2-purchase-verify` | `COMMERCE_PURCHASE_VERIFY_GENERAL, PURCHASE_ORDER_VERIFY_GENERAL` | `0xc63a0b648701...` |
| `6888` | `bc-s2p2-cloud-usage` | `CLOUD_RESOURCE_USAGE_GENERAL` | `0x349db8244419...` |
| `6889` | `bc-s2p2-sec-xbrl` | `FINANCIAL_DATA_GENERAL` | `0x2c6faae5a4e9...` |
| `6890` | `bc-s2p2-epmc-synthesis` | `RESEARCH_SYNTHESIS_GENERAL` | `0x30d65941a14d...` |
| `6891` | `bc-s2p2-storm-alert` | `STORM_ALERT_GENERAL` | `0xd7ee8791c0b2...` |
| `6892` | `bc-s2p2-contract-audit` | `CONTRACT_OBLIGATION_AUDIT_GENERAL` | `0x7c065e95402e...` |

---

## Track 02 — Evaluator Adapters (1 Live On-Chain Champion + 25 Permanent-Endpoint Challengers on `t2.sidecoo.com`)

All adapters target pinned foundation `minicheck-deberta-v3-large-512-with-ref-v1` (SHA-256 `ec915083f2861de46875bfafee1a9c93070d81d71a91cb22689a4adb4705b726`, `max_tokens=512`), are double-scored bit-exact via official `adapterexec`, and run behind HTTP 200 chunked RFC-8259 keepalive HTTPS.

### Live On-Chain Champion
- **`#1825 IMAGE_CAPTIONING`** — **`active / CHAMPION`** (`22/27 = 81.48%`, promoted on live devnode head-to-head evaluation, dethroning the incumbent champion!).

### Wave 5 Public-Benchmark Series (`https://t2.sidecoo.com/run/wave5_<FAMILY>`)
Trained exclusively on open-licensed human-annotated benchmarks (`LoRA+` 8× B/A LR ratio + cached-feature `LP-FT` + Bradley-Terry + KL-to-foundation regularization + `WiSE-FT`, **0 Track 03 rows used**) and gated on a frozen 5-part fail-closed blind release gate (`Test-A >= 80%`, `delta >= +5%`, exact McNemar `p < 0.05`, OOD `Test-B > 0`, `Guard drop <= 2%`). **7 of 10 passed all 5 gates and were shipped on-chain**; 3 (`FINANCIAL_DATA` `71.75%`, `CHAT_COMPLETION` `61.34%`, and `CODE_GENERATION` `51.61%`) were honestly held back under the frozen `>= 80%` bar — full report in [`track2/WAVE5-REPORT.md`](track2/WAVE5-REPORT.md).

| Reg ID | Intent Family | Open Benchmark (License) | Base Test-A | Wave 5 Test-A | Net Gain | Exact McNemar `p` | OOD Test-B Gain | Guard Delta | Model Card |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **`1940`** | `GRAMMAR_SPELL_CHECK` | BLiMP (`CC BY 4.0`) | `35.75%` | **`84.75%`** | **`+49.00%`** | **`1.40e-41`** | **`+53.00%`** (`95.5%`) | **`+8.67%`** | [`MODEL_CARD`](adapters/wave5/GRAMMAR_SPELL_CHECK.MODEL_CARD.md) |
| **`1955`** | `FACT_CHECK` | VitaminC (`CC BY-SA 3.0`) | `52.25%` | **`94.25%`** | **`+42.00%`** | **`1.19e-42`** | **`+9.50%`** (`91.0%`) | **`+8.00%`** | [`MODEL_CARD`](adapters/wave5/FACT_CHECK.MODEL_CARD.md) |
| **`1958`** | `CONTENT_VERIFICATION` | VitaminC (`CC BY-SA 3.0`) | `79.25%` | **`96.50%`** | **`+17.25%`** | **`9.46e-18`** | **`+0.50%`** (`54.0%`) | **`+15.67%`** | [`MODEL_CARD`](adapters/wave5/CONTENT_VERIFICATION.MODEL_CARD.md) |
| **`1966`** | `AI_TEXT_DETECTION` | RAID (`MIT`, ACL 2024) | `37.50%` | **`93.50%`** | **`+56.00%`** | **`2.21e-28`** | **`+61.50%`** (`98.5%`) | **`+14.67%`** | [`MODEL_CARD`](adapters/wave5/AI_TEXT_DETECTION.MODEL_CARD.md) |
| **`1972`** | `TEXT_CLASSIFICATION` | AG News + DBpedia-14 OOD (`CC BY-SA 3.0`) | `66.50%` | **`96.25%`** | **`+29.75%`** | **`2.41e-30`** | **`+9.00%`** (`96.5%`) | **`+13.33%`** | [`MODEL_CARD`](adapters/wave5/TEXT_CLASSIFICATION.MODEL_CARD.md) |
| **`1973`** | `URL_SCAN` | Phishing URL (`CC BY 4.0`) + ODbL OOD | `47.00%` | **`94.00%`** | **`+47.00%`** | **`2.02e-45`** | **`+35.50%`** (`83.0%`) | **`+7.00%`** | [`MODEL_CARD`](adapters/wave5/URL_SCAN.MODEL_CARD.md) |
| **`1978`** | `FRAUD_DETECTION` | Enron Email + UCI SMS OOD (`CC BY 4.0`) | `44.75%` | **`95.25%`** | **`+50.50%`** | **`1.02e-50`** | **`+11.00%`** (`62.0%`) | **`+6.33%`** | [`MODEL_CARD`](adapters/wave5/FRAUD_DETECTION.MODEL_CARD.md) |

### Additional Permanent-Endpoint Challengers Queued on Devnode (`https://t2.sidecoo.com`)
19 additional bit-exact verified `lora-v2` challengers served 24/7 via Cloudflare Named Tunnel `https://t2.sidecoo.com`:
- **6 Permanent Verified PK & No-Champion Challengers (`#2072–#2077`)**: `PLAGIARISM_DETECTION`, `PORT_SCAN_AUDIT`, `CODE_PATCH_VERIFY`, `SANCTIONS_SCREENING_MATCH`, `FRAUD_RISK`, `CORPORATE_REGISTRY_LOOKUP`.
- **4 Pre-Trained No-Champion Adapters (`#2078–#2081`)**: `COMMERCE_PURCHASE_VERIFY`, `CARRIER_SERVICEABILITY`, `RETURN_POLICY_VERIFY`, `SHIP_RATE_ETA` (120/120 held-out accuracy, positive margin gain over foundation).
- **9 Stage 2B Gentle Official PEFT (`#1825` Recipe) Adapters (`#2082–#2090`)**: 5 no-champion families (`CLOUD_RESOURCE_USAGE`, `CREDIT_SCORE_VERIFY`, `TELEGRAPH_KNOWLEDGE`, `THREAT_INTELLIGENCE`, `ONCHAIN_TX_LOOKUP`) + 4 low-score soft-champion targets (`MEDIA_FORENSIC_VERIFY`, `SATELLITE_IMAGERY_ANALYSIS`, `CRYPTO_TRANSFER_VERIFY`, `DNS_RECORD_LOOKUP`), all passing `--check-data` with 0% Track 03 reuse and 100% validation accuracy. Two additional rival challengers (`CONTRACT_OBLIGATION_AUDIT`, `DELIVERY_WINDOW_VERIFY`) were honestly held back after head-to-head margin comparison against incumbents `#1798`/`#1709`.

Full Keccak-256 & tx receipts: [`adapters/registered-adapters.json`](adapters/registered-adapters.json).

---

## Track 03 — Evaluation Pool Material (`4,649` Pure `eligible` Rows Across `137/137` Canonical Intents)

- **Live Devnode Readback**: **`4,649` pure `eligible` rows** (`7,048` total submitted across Waves 1–9, including Wave 9 defensive top-up of 12 thinnest judgment intents with `+192` zero-rejection anti-shortcut rows)
- **Complete Catalog Coverage**: **`137/137` active canonical intents (100% of catalog)** — including **32 keyless `truth_source` YAMLs** and unlocking 4 `<3`-submitter pools (`CREDIT_SCORE_VERIFY_GENERAL`, `EMBEDDING_GENERATION_GENERAL`, `DOCUMENT_AUTHENTICITY_GENERAL`, `RESEARCH_SYNTHESIS_GENERAL`)
- **Verified Anti-Shortcut & Zero-Leak Hygiene**: Whole-corpus shortcut audit ([`track3/shortcut_audit.json`](track3/shortcut_audit.json)) confirms **`ref-overlap` accuracy = `45.18%`** (below 50% random chance — neutralizing naive lexical-copying), **`chosen == truth` = `0.50%`**, and balanced length parity (`36.98%`). Zero raw prompts, truth, chosen, or rejected strings are published anywhere in this repository.
- **Verification Files**: [`track3/inventory.json`](track3/inventory.json) · [`track3/PROVENANCE.md`](track3/PROVENANCE.md) · [`track3/shortcut_audit.json`](track3/shortcut_audit.json) · [`INTEGRITY.md`](INTEGRITY.md)

---

## Telegraph MCP & Live Consumption Evidence

Redacted transcripts from `@telegraphprotocol/telegraph-protocol-mcp@latest` (wallet-escrow mode on Ethereum Sepolia, `$10` test USDC escrow tx `0xd9c34027d6816d909c24860bf8955c05130241d03f3f72a005ca7378a789b5f5`):

- **Day 1 (`2026-12-20 UTC`)**: [`mcp-evidence/2026-12-20-utc-mcp-wallet.json`](mcp-evidence/2026-12-20-utc-mcp-wallet.json) — 9/9 tool calls succeeded (`telegraph_account` reconciliation, `telegraph_find_intents`, `telegraph_ranking`, 5 paid ranked `telegraph_ask` queries).
- **Day 2 (`2026-12-21 UTC`)**: [`mcp-evidence/2026-12-21-utc-mcp-wallet.json`](mcp-evidence/2026-12-21-utc-mcp-wallet.json) — 9/9 tool calls succeeded (`telegraph_account`, `telegraph_find_miners`, 3 paid ranked `telegraph_ask`, and 3 direct paid `telegraph_ask_miner` hits on `6597`, `6599`, `6604`).
- **Day 3 (`2026-12-22 UTC`, MCP `v2.4.4`)**: [`mcp-evidence/2026-12-22-utc-mcp-wallet.json`](mcp-evidence/2026-12-22-utc-mcp-wallet.json) — 9/9 tool calls succeeded on latest `v2.4.4` (`telegraph_account`, `telegraph_find_miners`, 3 paid ranked `telegraph_ask`, and 3 direct paid `telegraph_ask_miner` hits on `6739`, `6808`, `6805`).
- **Day 4 (`2026-12-24 UTC`, MCP `v2.4.4`)**: [`mcp-evidence/2026-12-24-utc-mcp-wallet.json`](mcp-evidence/2026-12-24-utc-mcp-wallet.json) — live paid `telegraph_ask` + direct `telegraph_ask_miner` hits on upgraded Wave 4 miners (`bc-s2p2-air-quality`, `bc-s2p2-chem-pubchem`) with Sepolia wallet-escrow balance reconciliation (`CLEAN` secret-leak check).

---

## Quick Verification Commands

```bash
# Run the complete zero-dependency live verification across all 3 tracks + MCP transcripts
python3 verify.py --judge

# Live edge smoke-check (68 routes)
curl -s https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/health
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/sec-xbrl?ticker=AAPL"
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/air-quality?location=Tokyo"

# Track 02 Permanent Named Tunnel health & on-chain Champion check
curl -s https://t2.sidecoo.com/health
curl -s https://devnode.telegraphprotocol.com/api/wasm/1825
curl -s https://devnode.telegraphprotocol.com/api/wasm/1940

# Direct Devnode Track 01 & Track 03 verification
curl -s https://devnode.telegraphprotocol.com/api/miners/6597
curl -s "https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x4cdee4ce5a3fe761cf2b9bdffaf650476557b95b&limit=200"
```
