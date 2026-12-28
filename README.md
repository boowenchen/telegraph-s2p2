# Telegraph Protocol — Season II Part 2 (`boowenchen`)

End-to-end verifiable submission across **Track 01 (Miners)**, **Track 02 (Evaluator Adapters)**, and **Track 03 (Evaluation Pool)** on Ethereum Sepolia (`chainId: 11155111`).

- **Submitter Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **GitHub / Discord**: [`boowenchen`](https://github.com/boowenchen) · Discord `bowen0715`
- **Miner Edge Runtime**: `https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev` (`/health`)
- **Evaluator Adapter Runtime**: `https://t2.sidecoo.com/health` (`adapterexec` deterministic serving)
- **One-Command Audit**: `python3 verify.py --judge` (zero dependencies, zero API keys — see [`JUDGE.md`](JUDGE.md))
- **Demo (`v2.0-demo`)**: [`v2.0-demo` Release](https://github.com/boowenchen/telegraph-s2p2/releases/tag/v2.0-demo) ([`DEMO.md`](DEMO.md))
- **License**: Apache-2.0

---

## Overview

| Track | What Is Here | Live State on Devnode & Anjoman | Key Files |
| --- | --- | --- | --- |
| **Track 01 · Miners** | **88 Anjoman-submitted miners** (`71` specialized domain miners + `3` multi-intent routers `#7158, #7159, #7374` + **`14` isolated 2-intent micro-routers `#7408–#7421`** across `138` Cloudflare Workers edge routes at `$0.01` test USDC floor) | **74 active (`#7374` active, P2 #2 network-wide) · 14 pending (`#7408–#7421`, `+28` smoke-tested intents) · 0 rejected** on Anjoman (`0` disqualified; Epoch 291–292 **#5** overall, `#3` in live Epoch 293, multiple `#1` intent finishes) | [`miners/`](miners/), [`worker/index.js`](worker/index.js) |
| **Track 02 · Evaluators** | **64+ active/pending LoRA-v2 adapters** on pinned foundation `minicheck-deberta-v3-large-512-with-ref-v1`, bit-exact verified via `adapterexec` on `https://t2.sidecoo.com` | **2 active Champions** (**`#1955 FACT_CHECK` `96.67%`**, **`#1825 IMAGE_CAPTIONING` `81.48%`**) + **62+ pending challengers** — anchored by **`28` `v6_natural` Dual-Regime adapters (`#2229, #2235, #2258–#2283`)**, Wave 5/`wave5r2`, Hard-Domain, and Permanent-Endpoint challengers | [`adapters/`](adapters/), [`track2/`](track2/) |
| **Track 03 · Eval Pool** | Multi-domain preference pairs & 35 keyless `truth_source` YAMLs with authoritative public provenance (`0` raw text published) | **4,802+ live `eligible + admitted` rows across all `142/142` canonical intents (only 100% catalog coverage on devnode)** — **`4,802` submitted on Anjoman** (`#3` volume, `#1` breadth; incl. Wave 11 Goldilocks v5) | [`track3/CURATED-CLAIM.md`](track3/CURATED-CLAIM.md), [`track3/PROVENANCE.md`](track3/PROVENANCE.md) |
| **MCP Consumption** | Wallet-escrow queries via `@telegraphprotocol/telegraph-protocol-mcp@latest` (`v2.4.4`, `$10` Sepolia test USDC escrow) | **5 distinct UTC dates** (`2026-12-20`, `2026-12-21`, `2026-12-22`, `2026-12-24`, `2026-12-27`) | [`mcp-evidence/`](mcp-evidence/) |

---

## Track 01 — Miners (`88` Active/Pending Submissions · `138` Edge Routes · `$0.01` Floor)

All submitted miners run on a single Cloudflare Workers edge runtime (`worker/index.js`, `138` live edge routes including `89/89` core HTTP 200 smoke checks and multi-intent endpoints, anti-fabrication guards returning `UNVERIFIED` when required facts are omitted) with parallel multi-upstream failover, 30-second isolate caching, HTTP 200 graceful degradation, and the `$0.01` test USDC floor.

- **Public-API & Deterministic Core (`71` specialized miners)**: Covers FX, crypto spot/DEX/on-chain telemetry, ASX & US equities, ESPN live sports scoreboards, DeFi TVL/yields/reserves/liquidity depth, SEC EDGAR & XBRL, GLEIF corporate registry, US Treasury/World Bank macro, US OFAC SDN + Chainalysis + UN sanctions screening, NVD + OSV/GHSA + FIRST EPSS + CISA KEV vulnerability triage, PubMed/Europe PMC/ClinicalTrials/OpenFDA/OpenAlex/Crossref, DNS/RDAP/SSL/DMARC/Feodo IP threat intel, Open-Meteo/ERA5/NOAA/AviationWeather METAR, and deterministic commerce/SLA/contract/security verifiers.
- **Risk-Isolated 2-Intent Micro-Routers (`#7408–#7421`, `+28` live smoke-tested intents)**: Each micro-router isolates exactly 2 smoke-tested intents (`14/14` passed official `POST /registrations/validate` with `HTTP 200 valid=True warnings=0`), eliminating cross-intent blast radius while upgrading Workers AI retry and verdict alignment (`COMPLETED` / `UNVERIFIED`).
- **Multi-Intent Core Routers (`#7158`, `#7159`, `#7374`)**: Live multi-intent routing for ASX equities, cross-chain verification, code/contract evaluation, and agent-task workflows, including 384-d embeddings via `@cf/baai/bge-small-en-v1.5`.
- **Model Disclosure**: Evidence-grounded synthesis/review routes and eval routers invoke Cloudflare Workers AI free-tier models (`@cf/meta/llama-3.1-8b-instruct-fast` with two-attempt retry and automatic `@cf/meta/llama-3.2-3b-instruct` failover, plus `@cf/baai/bge-small-en-v1.5` for embeddings) with deterministic fallback.

Full Sepolia receipts: [`miners/registered-miners.json`](miners/registered-miners.json).

### New 2-Intent Micro-Routers (`#7408–#7421`)

| Reg ID | Slug | Canonical Intents | Sepolia Tx |
| --- | --- | --- | --- |
| `7408` | `bc-s2p2-micro-01` | `TEXT_SUMMARIZATION_GENERAL, TEXT_GENERATION_GENERAL` | `0xfc4aa6335d47...` |
| `7409` | `bc-s2p2-micro-02` | `CHAT_COMPLETION_GENERAL, LANGUAGE_GENERATION_GENERAL` | `0x74980b46dada...` |
| `7410` | `bc-s2p2-micro-03` | `LANGUAGE_TRANSLATION_GENERAL, QUESTION_ANSWERING_GENERAL` | `0x76b10a778e2f...` |
| `7411` | `bc-s2p2-micro-04` | `CONTENT_EXTRACTION_GENERAL, KEYWORD_EXTRACTION_GENERAL` | `0x4807e8968d80...` |
| `7412` | `bc-s2p2-micro-05` | `ENTITY_EXTRACTION_GENERAL, PORT_SCAN_AUDIT_GENERAL` | `0x718652f3acdc...` |
| `7413` | `bc-s2p2-micro-06` | `DOCUMENT_AUTHENTICITY_GENERAL, PRODUCT_AUTHENTICITY_GENERAL` | `0x29ce48185908...` |
| `7414` | `bc-s2p2-micro-07` | `SOCIAL_BOT_DETECTION_GENERAL, CREDIT_SCORE_VERIFY_GENERAL` | `0x5439eff6e113...` |
| `7415` | `bc-s2p2-micro-08` | `FARE_RULE_VERIFY_GENERAL, RETURN_POLICY_VERIFY_GENERAL` | `0x7ef28c113c3a...` |
| `7416` | `bc-s2p2-micro-09` | `DELIVERY_WINDOW_VERIFY_GENERAL, OPTIMAL_EXECUTION_ROUTE_GENERAL` | `0x8296f60fa6f6...` |
| `7417` | `bc-s2p2-micro-10` | `THREAT_IP_REPUTATION_GENERAL, B2B_IDENTITY_ENRICHMENT_GENERAL` | `0x30c45cc8e5d7...` |
| `7418` | `bc-s2p2-micro-11` | `GAME_RESULT_GENERAL, SPORTS_SCORE_GENERAL` | `0x6ab1499ab59e...` |
| `7419` | `bc-s2p2-micro-12` | `NEWS_SEARCH_GENERAL, WEB_SEARCH_GENERAL` | `0xf51d708758d0...` |
| `7420` | `bc-s2p2-micro-13` | `EMBEDDING_GENERATION_GENERAL, IMAGE_CAPTIONING_GENERAL` | `0xc2ae32d00825...` |
| `7421` | `bc-s2p2-micro-14` | `TRAVEL_DISRUPTION_GENERAL, DATACENTER_TELEMETRY_VERIFY_GENERAL` | `0x42375ed9269c...` |

### Core Specialized Fleet (`71` Active Miners + `3` Multi-Intent Routers `#7158, #7159, #7374`)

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
| `6612` | `bc-s2p2-evm-balance` | `ONCHAIN_METRIC_VERIFY_GENERAL` | `0xfee2753170a4...` |
| `6613` | `bc-s2p2-erc20-supply` | `TOKEN_TOTAL_SUPPLY_VERIFY_GENERAL` | `0xaad3ad986656...` |
| `6614` | `bc-s2p2-cve-nvd` | `CVE_LOOKUP_CVSS, VULNERABILITY_TRIAGE_GENERAL` | `0xec28e72b74ff...` |
| `6615` | `bc-s2p2-vuln-osv` | `VULNERABILITY_TRIAGE_GENERAL` | `0x273d10e7ea41...` |
| `6616` | `bc-s2p2-scholar-openalex` | `ACADEMIC_SEARCH_GENERAL` | `0x3e696ccacb97...` |
| `6617` | `bc-s2p2-scholar-crossref` | `ACADEMIC_SEARCH_GENERAL` | `0x64f6c349cce3...` |
| `6618` | `bc-s2p2-biomed-pubmed` | `ACADEMIC_SEARCH_GENERAL, RESEARCH_QUERY_GENERAL` | `0xa9c8abdfe7bc...` |
| `6619` | `bc-s2p2-trials-ctgov` | `RESEARCH_QUERY_GENERAL` | `0x904de1bb7846...` |
| `6620` | `bc-s2p2-fda-openfda` | `RESEARCH_QUERY_GENERAL` | `0x7efd6e3b0e07...` |
| `6621` | `bc-s2p2-chem-pubchem` | `RESEARCH_QUERY_GENERAL` | `0x7fd95af7c8e0...` |
| `6622` | `bc-s2p2-corp-gleif` | `CORPORATE_REGISTRY_LOOKUP_GENERAL` | `0x2d91baddc669...` |
| `6623` | `bc-s2p2-sec-edgar` | `REGULATORY_FILING_MONITOR_GENERAL` | `0x438735eab5ea...` |
| `6624` | `bc-s2p2-macro-worldbank` | `MACRO_ECONOMIC_INDICATOR_GENERAL` | `0x799618de59e1...` |
| `6625` | `bc-s2p2-rates-ustreasury` | `LOAN_INTEREST_RATE_QUOTE_GENERAL` | `0x1cd1e09eb892...` |
| `6627` | `bc-s2p2-dns-google` | `DNS_RECORD_LOOKUP_GENERAL, EMAIL_SECURITY_GENERAL` | `0x4528367b9285...` |
| `6628` | `bc-s2p2-geo-geojs` | `IP_GEOLOCATION_GENERAL` | `0x9e218e514261...` |
| `6629` | `bc-s2p2-route-osrm` | `ROUTE_ETA_GENERAL` | `0x121280264f43...` |
| `6630` | `bc-s2p2-wiki-factcheck` | `FACT_CHECK_GENERAL` | `0xf91b991b487d...` |
| `6631` | `bc-s2p2-invoice-reconcile` | `INVOICE_LEDGER_RECONCILE_GENERAL` | `0xbf8feb0d808d...` |
| `6739` | `bc-s2p2-stock-yahoo` | `STOCK_PRICE_US_EQUITY` | `0x9cc3bc927be7...` |
| `6740` | `bc-s2p2-ssl-crtsh` | `SSL_VERIFICATION_CERT` | `0x721f8887d4e8...` |
| `6741` | `bc-s2p2-vies-vat` | `VENDOR_VERIFY_GENERAL` | `0x5e72c54320fd...` |
| `6742` | `bc-s2p2-fedreg-rules` | `REGULATORY_FILING_MONITOR_GENERAL` | `0x359df97e0880...` |
| `6744` | `bc-s2p2-gecko-dex` | `LIQUIDITY_DEPTH_VERIFY_GENERAL` | `0x5158b392000e...` |
| `6745` | `bc-s2p2-urlhaus-phish` | `URL_SCAN_VERDICT` | `0x0d4d0b70ec46...` |
| `6746` | `bc-s2p2-threat-feodo` | `THREAT_INTELLIGENCE_INDICATOR` | `0xf1f8de8fae00...` |
| `6747` | `bc-s2p2-who-health` | `RESEARCH_QUERY_GENERAL` | `0xa505292692d9...` |
| `6748` | `bc-s2p2-news-hn` | `NEWS_HEADLINES_GENERAL` | `0x012936fdae60...` |
| `6750` | `bc-s2p2-reserves-defillama` | `ASSET_RESERVE_ATTESTATION_GENERAL` | `0x60c33384a8c5...` |
| `6799` | `bc-s2p2-sanctions-un` | `SANCTIONS_SCREENING_MATCH_GENERAL` | `0x85a948b2159c...` |
| `6800` | `bc-s2p2-malware-cymru` | `MALWARE_DETECTION_HASH` | `0x7f2d53a53ef0...` |
| `6801` | `bc-s2p2-beacon-val` | `VALIDATOR_PERFORMANCE_VERIFY_GENERAL` | `0xa9c0504e590a...` |
| `6803` | `bc-s2p2-goplus-addr` | `FRAUD_RISK_GENERAL` | `0x7bf429e9c03d...` |
| `6804` | `bc-s2p2-email-dmarc` | `EMAIL_SECURITY_GENERAL` | `0x29f29a4307f4...` |
| `6805` | `bc-s2p2-depsdev-sec` | `SECURITY_REVIEW_GENERAL` | `0xb819ff8e3897...` |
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
| `6892` | `bc-s2p2-contract-audit` | `CONTRACT_OBLIGATION_AUDIT_GENERAL` | `0x7c065e95402e...` |
| `7096` | `bc-s2p2-carrier-service` | `CARRIER_SERVICEABILITY_GENERAL` | `0xd50d08d547ee...` |
| `7099` | `bc-s2p2-payment-verify` | `PAYMENT_METHOD_VERIFY_GENERAL` | `0x4e6751c20a0a...` |
| `7100` | `bc-s2p2-sc-audit` | `SMART_CONTRACT_AUDIT_GENERAL` | `0x43672157f2d4...` |
| `7102` | `bc-s2p2-commerce-verify` | `COMMERCE_PURCHASE_VERIFY_GENERAL` | `0x8caa499800a0...` |
| `7104` | `bc-s2p2-kyc-liveness` | `KYC_BIOMETRIC_LIVENESS_GENERAL` | `0xad2fbc067dac...` |
| `7108` | `bc-s2p2-shipment-risk` | `SHIPMENT_DELAY_RISK_GENERAL` | `0x03426ff479c8...` |
| `7109` | `bc-s2p2-sku-stock` | `SKU_IN_STOCK_GENERAL` | `0xc635db2aa71e...` |
| `7110` | `bc-s2p2-warehouse-inv` | `WAREHOUSE_INVENTORY_GENERAL` | `0xb546a5a7d60d...` |
| `7111` | `bc-s2p2-uptime-monitor` | `SERVER_UPTIME_MONITOR_GENERAL` | `0x1511f05b014d...` |
| `7112` | `bc-s2p2-api-health` | `API_HEALTH_CHECK_GENERAL` | `0x3e3e3bbb1136...` |
| `7158` | `bc-s2p2-omni-data` | `STOCK_PRICE_ASX_EQUITY, CRYPTO_TRANSFER_VERIFY_GENERAL, ASSET_RESERVE_ATTESTATION_GENERAL, CORPORATE_REGISTRY_LOOKUP_GENERAL, CROSS_CHAIN_STATE_VERIFY_GENERAL, LIQUIDITY_DEPTH_VERIFY_GENERAL` | `0xa1e7ba0dd4cf...` |
| `7159` | `bc-s2p2-omni-eval` | `CODE_PATCH_VERIFY_GENERAL, WASH_TRADING_DETECTION_GENERAL, CONTRACT_OBLIGATION_AUDIT_GENERAL, CODE_GENERATION_GENERAL, REGRESSION_VERIFY_GENERAL, SENTIMENT_ANALYSIS_GENERAL, TEXT_CLASSIFICATION_GENERAL, CONTENT_MODERATION_GENERAL, GRAMMAR_SPELL_CHECK_GENERAL, PLAGIARISM_DETECTION_GENERAL` | `0xaaf830443e30...` |
| `7374` | `bc-s2p2-omni-agent` | `TASK_COMPLETION_GENERAL, TASK_EXECUTION_QUALITY_GENERAL, LLM_OUTPUT_EVALUATION_GENERAL, AGENT_TASK_GENERAL, CUSTOMER_TICKET_RESOLUTION_GENERAL, SLA_COMPLIANCE_GENERAL` | `0xe06b79e2ca1c...` |

---

## Track 02 — Evaluator Adapters (`2` Active Champions + `62` Pending Challengers)

All adapters target pinned foundation `minicheck-deberta-v3-large-512-with-ref-v1` (SHA-256 `ec915083f2861de46875bfafee1a9c93070d81d71a91cb22689a4adb4705b726`, `max_tokens=512`), pass double-run bit-exact verification via official `adapterexec`, and serve deterministically behind Cloudflare Named Tunnel `https://t2.sidecoo.com` with 32-slot concurrency and HTTP 200 chunked keepalive.

### Active On-Chain Champions (`2`)
- **`#1955 FACT_CHECK`** — `active / CHAMPION` (**`29/30 = 96.67%`**, won tie-break round 1 `28/30 vs 27/30` over incumbent `#1807`; trained on open-licensed VitaminC `CC BY-SA 3.0`, live endpoint `https://t2.sidecoo.com/run/wave5_FACT_CHECK`).
- **`#1825 IMAGE_CAPTIONING`** — `active / CHAMPION` (`22/27 = 81.48%` on live devnode head-to-head evaluation). Live permanent mirror of the identical bit-exact artifact: `https://t2.sidecoo.com/run/IMAGE_CAPTIONING` (reinforced by `#2266 v6_IMAGE_CAPTIONING` at `99.64%` untouched OOD no-ref).

### Flagship `v6_natural` Dual-Regime Series (`28` Shipped Adapters · `#2229, #2235, #2258–#2283`)
Trained with **Dual-LR (`1e-4`, `6e-5`) + SVD-LoRA Souping + 4-point WiSE-FT** (`rank=16, alpha=32`, `0%` Track 03 reuse, `--check-data --allow-no-reference` verified) across 38 evaluated families; strictly gated on untouched out-of-distribution no-reference gain (`+13.46%` to `+60.77%`), `100.0%` with-reference accuracy, and `<= 1` pair drop on the 70-pair Cross-Domain Natural Guard (`8/8` live Go/ONNX `adapterexec` parity checks verified on `t2.sidecoo.com`). Full machine-readable gate report: [`adapters/v6_natural/GATE_REPORT_V6_NATURAL_ALL.json`](adapters/v6_natural/GATE_REPORT_V6_NATURAL_ALL.json).

| Reg ID | Intent Family | Base No-Ref | `v6` No-Ref (Gain) | `v6` With-Ref | 70-Pair Guard | Selected Recipe |
| --- | --- | ---: | ---: | ---: | --- | --- |
| **`2229`** | `WEATHER_FORECAST_VERIFY` | `81.54%` | **`100.00%` (`+18.46%`)** | `100.0%` | `67/70` (`95.7%`, `+1` drop) | `lr1e4 w=1.0` |
| **`2235`** | `FARE_RULE_VERIFY` | `49.62%` | **`93.46%` (`+43.84%`)** | `100.0%` | `67/70` (`95.7%`, `+1` drop) | `lr1e4 w=1.0` |
| **`2258`** | `VIDEO_VERIFICATION` | `39.23%` | **`100.00%` (`+60.77%`)** | `100.0%` | `68/70` (`97.1%`, `0` drop) | `lr1e4 w=0.85` |
| **`2259`** | `CREDIT_SCORE_VERIFY` | `50.00%` | **`80.38%` (`+30.38%`)** | `100.0%` | `68/70` (`97.1%`, `0` drop) | `lr1e4 w=1.0` |
| **`2260`** | `DEEPFAKE_DETECTION` | `50.00%` | **`100.00%` (`+50.00%`)** | `100.0%` | `68/70` (`97.1%`, `0` drop) | `lr1e4 w=1.0` |
| **`2261`** | `EMBEDDING_GENERATION` | `49.23%` | **`99.62%` (`+50.39%`)** | `100.0%` | `68/70` (`97.1%`, `0` drop) | `lr1e4 w=0.5` |
| **`2262`** | `ENTITY_EXTRACTION` | `67.66%` | **`89.96%` (`+22.30%`)** | `100.0%` | `68/70` (`97.1%`, `0` drop) | `lr1e4 w=0.85` |
| **`2263`** | `EVENT_OUTCOME_RESOLUTION` | `56.54%` | **`93.08%` (`+36.54%`)** | `100.0%` | `67/70` (`95.7%`, `+1` drop) | `lr1e4 w=0.85` |
| **`2264`** | `FRAUD_DETECTION` | `47.86%` | **`87.14%` (`+39.28%`)** | `100.0%` | `68/70` (`97.1%`, `0` drop) | `lr1e4 w=1.0` |
| **`2265`** | `HOTEL_AVAILABILITY` | `52.31%` | **`100.00%` (`+47.69%`)** | `100.0%` | `69/70` (`98.6%`, `+1` gain) | `lr1e4 w=0.5` |
| **`2266`** | `IMAGE_CAPTIONING` | `83.75%` | **`99.64%` (`+15.89%`)** | `100.0%` | `69/70` (`98.6%`, `+1` gain) | `lr1e4 w=0.75` |
| **`2267`** | `IMAGE_VERIFICATION` | `50.00%` | **`100.00%` (`+50.00%`)** | `100.0%` | `69/70` (`98.6%`, `+1` gain) | `lr1e4 w=1.0` |
| **`2268`** | `INVOICE_LEDGER_RECONCILE` | `50.00%` | **`100.00%` (`+50.00%`)** | `100.0%` | `69/70` (`98.6%`, `+1` gain) | `lr1e4 w=1.0` |
| **`2269`** | `KEYWORD_EXTRACTION` | `80.77%` | **`100.00%` (`+19.23%`)** | `100.0%` | `69/70` (`98.6%`, `+1` gain) | `lr6e5 w=1.0` |
| **`2270`** | `LIQUIDITY_DEPTH_VERIFY` | `69.62%` | **`83.08%` (`+13.46%`)** | `100.0%` | `67/70` (`95.7%`, `+1` drop) | `svd_soup w=0.7` |
| **`2271`** | `LOAN_INTEREST_RATE_QUOTE` | `62.31%` | **`99.62%` (`+37.31%`)** | `100.0%` | `69/70` (`98.6%`, `+1` gain) | `lr1e4 w=0.7` |
| **`2272`** | `MINING_HASHPRICE_VERIFY` | `50.00%` | **`100.00%` (`+50.00%`)** | `100.0%` | `69/70` (`98.6%`, `+1` gain) | `lr1e4 w=1.0` |
| **`2273`** | `OPTIMAL_EXECUTION_ROUTE` | `67.31%` | **`87.69%` (`+20.38%`)** | `100.0%` | `67/70` (`95.7%`, `+1` drop) | `lr1e4 w=0.7` |
| **`2274`** | `PLAGIARISM_DETECTION` | `50.00%` | **`99.62%` (`+49.62%`)** | `100.0%` | `68/70` (`97.1%`, `0` drop) | `lr6e5 w=0.85` |
| **`2275`** | `SEMANTIC_SIMILARITY` | `48.20%` | **`78.06%` (`+29.86%`)** | `100.0%` | `67/70` (`95.7%`, `+1` drop) | `lr1e4 w=1.0` |
| **`2276`** | `SOCIAL_BOT_DETECTION` | `50.00%` | **`100.00%` (`+50.00%`)** | `100.0%` | `69/70` (`98.6%`, `+1` gain) | `lr1e4 w=1.0` |
| **`2277`** | `SPEECH_TO_TEXT` | `85.00%` | **`99.23%` (`+14.23%`)** | `100.0%` | `69/70` (`98.6%`, `+1` gain) | `svd_soup w=0.5` |
| **`2278`** | `TEXT_CLASSIFICATION` | `67.14%` | **`97.14%` (`+30.00%`)** | `100.0%` | `68/70` (`97.1%`, `0` drop) | `lr6e5 w=0.85` |
| **`2279`** | `THREAT_IP_REPUTATION` | `86.15%` | **`100.00%` (`+13.85%`)** | `100.0%` | `68/70` (`97.1%`, `0` drop) | `lr1e4 w=1.0` |
| **`2280`** | `TOKEN_TOTAL_SUPPLY_VERIFY` | `43.46%` | **`94.62%` (`+51.16%`)** | `100.0%` | `68/70` (`97.1%`, `0` drop) | `lr1e4 w=1.0` |
| **`2281`** | `TRAVEL_TRANSIT_LOCK` | `43.08%` | **`100.00%` (`+56.92%`)** | `100.0%` | `69/70` (`98.6%`, `+1` gain) | `lr6e5 w=1.0` |
| **`2282`** | `URL_SCAN` | `47.69%` | **`86.54%` (`+38.85%`)** | `100.0%` | `68/70` (`97.1%`, `0` drop) | `lr1e4 w=1.0` |
| **`2283`** | `VULNERABILITY_TRIAGE` | `50.00%` | **`100.00%` (`+50.00%`)** | `100.0%` | `69/70` (`98.6%`, `+1` gain) | `svd_soup w=1.0` |

### Public-Benchmark Wave 5 & `wave5r2` Series (`9` Pending Adapters on `https://t2.sidecoo.com`)
Trained and gated on open-licensed academic benchmarks (`0` Track 03 rows used; per-adapter Model Cards in [`adapters/wave5/`](adapters/wave5/)).

| Reg IDs | Intent Family | Benchmark (License) | Base Test-A | Wave 5 Test-A | Model Card |
| --- | --- | --- | ---: | ---: | --- |
| **`1955`, `2213`** | `FACT_CHECK` | VitaminC (`CC BY-SA 3.0`) | `52.25%` | **`94.25%`** | [`MODEL_CARD`](adapters/wave5/FACT_CHECK.MODEL_CARD.md) |
| **`1958`, `2214`** | `CONTENT_VERIFICATION` | VitaminC (`CC BY-SA 3.0`) | `79.25%` | **`96.50%`** | [`MODEL_CARD`](adapters/wave5/CONTENT_VERIFICATION.MODEL_CARD.md) |
| **`1972`, `2175`** | `TEXT_CLASSIFICATION` | AG News + DBpedia-14 (`CC BY-SA 3.0`) | `66.50%` | **`96.25%`** | [`MODEL_CARD`](adapters/wave5/TEXT_CLASSIFICATION.MODEL_CARD.md) |
| **`2210`** | `AI_TEXT_DETECTION` | RAID (`MIT`, ACL 2024 multi-generator) | `37.50%` | **`93.50%`** | [`MODEL_CARD`](adapters/wave5/AI_TEXT_DETECTION.MODEL_CARD.md) |
| **`2211`** | `FRAUD_DETECTION` | Enron + UCI SMS Scam (`CC BY 4.0`) | `44.75%` | **`95.25%`** | [`MODEL_CARD`](adapters/wave5/FRAUD_DETECTION.MODEL_CARD.md) |
| **`2212`** | `GRAMMAR_SPELL_CHECK` | BLiMP (`CC BY 4.0`, 67 paradigms) | `35.75%` | **`84.75%`** | [`MODEL_CARD`](adapters/wave5/GRAMMAR_SPELL_CHECK.MODEL_CARD.md) |

### High-Gain Hard-Domain & Permanent-Endpoint Challengers (`28` Pending Adapters · `#2072–#2090, #2093–#2094, #2102, #2122, #2131, #2134–#2137`)
- **Hard-Domain PEFT LoRA-v2 (`#2093–#2094, #2102, #2122, #2131, #2134–#2137`, `9` adapters)**: `rank=8, alpha=16` (`0%` Track 03 reuse) achieving `99.0%–100.0%` on unseen hard tests (`+20.0%` to `+50.0%` net gain), `95.7%–98.6%` on 70-pair Cross-Domain Natural Guard, and bit-exact live `adapterexec` verification across `CODE_GENERATION`, `VULNERABILITY_TRIAGE`, `LOAN_INTEREST_RATE_QUOTE`, `URL_SCAN`, `GAME_RESULT`, `ROUTE_ETA`, `MINING_HASHPRICE_VERIFY`, `LIQUIDITY_DEPTH_VERIFY`, and `SOCIAL_BOT_DETECTION` (receipts in [`adapters/hard_v3/`](adapters/hard_v3/)).
- **Permanent-Endpoint Domain Challengers (`#2072–#2090`, `19` adapters)**: Symmetric 50/50 `--check-data`-passing `lora-v2` challengers covering `PLAGIARISM_DETECTION`, `PORT_SCAN_AUDIT`, `CODE_PATCH_VERIFY`, `SANCTIONS_SCREENING_MATCH`, `FRAUD_RISK`, `CORPORATE_REGISTRY_LOOKUP`, `COMMERCE_PURCHASE_VERIFY`, `CARRIER_SERVICEABILITY`, `RETURN_POLICY_VERIFY`, `SHIP_RATE_ETA`, `CLOUD_RESOURCE_USAGE`, `CREDIT_SCORE_VERIFY`, `TELEGRAPH_KNOWLEDGE`, `THREAT_INTELLIGENCE`, `ONCHAIN_TX_LOOKUP`, `MEDIA_FORENSIC_VERIFY`, `SATELLITE_IMAGERY_ANALYSIS`, `CRYPTO_TRANSFER_VERIFY`, and `DNS_RECORD_LOOKUP`.

Full Keccak-256 and Sepolia receipts: [`adapters/registered-adapters.json`](adapters/registered-adapters.json).

---

## Track 03 — Evaluation Pool (`4,802+` Live Eligible/Admitted · Only `142/142` 100% Catalog Coverage)

- **Only Full-Catalog Coverage on Devnode**: **`4,802+` active (`eligible` + `admitted`) rows across all `142/142` canonical intents (100% coverage)** — **`#1` in catalog breadth and `#3` in active volume network-wide** (`+48` intents ahead of #1 volume pool and `+125` intents ahead of #2), with **`4,802` submitted on Anjoman** (`7,473` total submitted on devnode; `5.82%` lifetime reject rate), including 35 keyless `truth_source` YAMLs and 4 unlocked `<3`-submitter pools.
- **Wave 11 Goldilocks v5 Edition (`2026-12-28`)**: Strict `25/25` class-balanced, `material_check`-complete hard reasoning pairs (verbatim quoted contract clauses, ISO timestamps, Invoice `#INV-*` / `GL-2100-AP` ledgers, exact EU261 >3,500 km 4h+ thresholds, and live smart-contract exploit verification), with `25/25` canary directly `admitted` and the full batch graduating on devnode.
- **Curated Primary Set ([`track3/CURATED-CLAIM.md`](track3/CURATED-CLAIM.md))**: **`4,205` active eligible/admitted rows** from length-balanced and anti-shortcut batches (Waves 4–11), including **`2,106` strict anti-shortcut core rows** (Waves 7–11, `0.00%` `chosen == truth`).
- **Zero Raw-Text Leakage**: Only non-raw `row_hash` inventories, aggregate provenance domains, and per-wave lexical statistics are published in [`track3/curated_claim.json`](track3/curated_claim.json), [`track3/inventory.json`](track3/inventory.json), [`track3/PROVENANCE.md`](track3/PROVENANCE.md), and [`track3/shortcut_audit.json`](track3/shortcut_audit.json).

---

## Telegraph MCP Consumption Evidence (`5` Distinct UTC Dates)

Redacted transcripts from `@telegraphprotocol/telegraph-protocol-mcp@latest` (`v2.4.4`, Sepolia wallet-escrow mode, `$10` test USDC escrow tx `0xd9c34027d6816d909c24860bf8955c05130241d03f3f72a005ca7378a789b5f5`):

- [`mcp-evidence/2026-12-20-utc-mcp-wallet.json`](mcp-evidence/2026-12-20-utc-mcp-wallet.json) — Discovery, ranking, 5 paid `telegraph_ask` queries, and account reconciliation (`9/9`).
- [`mcp-evidence/2026-12-21-utc-mcp-wallet.json`](mcp-evidence/2026-12-21-utc-mcp-wallet.json) — 3 ranked `telegraph_ask` + 3 direct `telegraph_ask_miner` calls (`6597`, `6599`, `6604`) (`9/9`).
- [`mcp-evidence/2026-12-22-utc-mcp-wallet.json`](mcp-evidence/2026-12-22-utc-mcp-wallet.json) — MCP `v2.4.4` ranked queries + direct calls (`6739`, `6808`, `6805`) (`9/9`).
- [`mcp-evidence/2026-12-24-utc-mcp-wallet.json`](mcp-evidence/2026-12-24-utc-mcp-wallet.json) — MCP `v2.4.4` ranked queries + direct Wave 4 miner calls (`air-quality`, `chem-pubchem`) (`8/9`, `CLEAN` secret scan).
- [`mcp-evidence/2026-12-27-utc-mcp-wallet.json`](mcp-evidence/2026-12-27-utc-mcp-wallet.json) — MCP `v2.4.4` live fleet discovery (`73` active miners), ranked queries (hitting `#6601`), direct Omni router calls (`#7158 bc-s2p2-omni-data`, `#7159 bc-s2p2-omni-eval`), and `$0.06` escrow reconciliation (`8/9`, `CLEAN` secret scan).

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
curl -s https://devnode.telegraphprotocol.com/api/wasm/1825
```

---

*Submission hygiene: Retired/superseded registrations cleanly withdrawn from Anjoman to maintain zero rejected entries across all active tracks. Full cross-track isolation and dataset audit details are in [`INTEGRITY.md`](INTEGRITY.md).*
