# Telegraph Protocol — Season II Part 2 (`boowenchen`)

End-to-end verifiable submission across **Track 01 (Miners)**, **Track 02 (Evaluator Adapters)**, and **Track 03 (Evaluation Pool)** on Ethereum Sepolia (`chainId: 11155111`).

- **Submitter Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **GitHub / Discord**: [`boowenchen`](https://github.com/boowenchen) · Discord `bowen0715`
- **Miner Edge Runtime**: `https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev` (`/health`)
- **Evaluator Adapter Runtime**: `https://t2.sidecoo.com/health` (`adapterexec` deterministic serving)
- **Quick Verification**: `python3 verify.py --judge` (zero dependencies, zero API keys — see [`JUDGE.md`](JUDGE.md))
- **Demo (`v2.0-demo`)**: [`v2.0-demo` Release](https://github.com/boowenchen/telegraph-s2p2/releases/tag/v2.0-demo) ([`DEMO.md`](DEMO.md))
- **License**: Apache-2.0

---

## Overview

| Track | What Is Here | Live State on Devnode | Key Files |
| --- | --- | --- | --- |
| **Track 01 · Miners** | **82 registered miners** (`71` specialized domain miners + `11` multi-intent Omni routers covering **`137/137` (100%)** of canonical on-chain intents across `168` edge routes on Cloudflare Workers, `$0.01` test USDC floor) | **73 active · 9 pending (`#7372–#7377`, `#7381–#7383`, `+62` intents -> `137/137`) · 0 rejected** on Anjoman (`0` disqualified; Epoch 285–288 `#4`, peak `33.09` pts in Epoch 289) | [`miners/`](miners/), [`worker/index.js`](worker/index.js) |
| **Track 02 · Evaluators** | **32 active/pending LoRA-v2 adapters** targeting pinned foundation `minicheck-deberta-v3-large-512-with-ref-v1`, bit-exact verified via `adapterexec` | **1 active Champion** (`#1825 IMAGE_CAPTIONING`, `81.48%`) + **31 pending challengers** (incl. Wave 5 `r2` `#2175, #2213–#2214` + `v6_natural` dual-regime series in pipeline) on `t2.sidecoo.com` | [`adapters/`](adapters/), [`track2/`](track2/) |
| **Track 03 · Eval Pool** | Multi-domain preference pairs and 35 keyless `truth_source` YAMLs with authoritative public provenance (`0` raw text published) | **4,660 live eligible/admitted rows across 142/142 intents (only 100% catalog coverage on devnode)** — **4,660/4,660 submitted on Anjoman** (`4,158` curated primary; `2,059` anti-shortcut core) | [`track3/CURATED-CLAIM.md`](track3/CURATED-CLAIM.md), [`track3/PROVENANCE.md`](track3/PROVENANCE.md) |
| **MCP Consumption** | Wallet-escrow queries via `@telegraphprotocol/telegraph-protocol-mcp@latest` (`v2.4.4`, `$10` Sepolia test USDC escrow) | **5 distinct UTC dates** (`2026-12-20`, `2026-12-21`, `2026-12-22`, `2026-12-24`, `2026-12-27`) | [`mcp-evidence/`](mcp-evidence/) |

---

## Track 01 — Miners (`82` Registered Submissions · `137/137` Canonical Intents · `168` Edge Routes)

All submitted miners run on a single Cloudflare Workers edge runtime (`worker/index.js`, `89/89` core HTTP 200 smoke checks + `79` multi-intent Omni router endpoints, anti-fabrication checks returning `UNVERIFIED` when required facts are absent) with parallel multi-upstream failover, 30-second isolate caching, HTTP 200 graceful degradation on upstream exhaustion, and the `$0.01` test USDC floor.

- **Public-API & Deterministic Core**: Covers FX, crypto spot/DEX/on-chain telemetry, ASX & US equities, ESPN live sports scoreboards, DeFi TVL/yields/reserves/liquidity depth, SEC EDGAR & XBRL, GLEIF corporate registry, US Treasury/World Bank macro, US OFAC SDN + Chainalysis + UN sanctions screening, NVD + OSV/GHSA + FIRST EPSS + CISA KEV vulnerability triage, PubMed/Europe PMC/ClinicalTrials/OpenFDA/OpenAlex/Crossref, DNS/RDAP/SSL/DMARC/Feodo IP threat intel, Open-Meteo/ERA5/NOAA/AviationWeather METAR, and deterministic commerce/SLA/contract/security verifiers.
- **Multi-Intent Omni Routers (`#7158–#7159`, `#7372–#7377`, `#7381–#7383`)**: 11 risk-isolated multi-intent Omni routers (`bc-s2p2-omni-data`, `bc-s2p2-omni-eval`, `bc-s2p2-omni-nlp`, `bc-s2p2-omni-extract`, `bc-s2p2-omni-agent`, `bc-s2p2-omni-trust`, `bc-s2p2-omni-ops`, `bc-s2p2-omni-live`, `bc-s2p2-omni-realtime6`, `bc-s2p2-omni-media5`, `bc-s2p2-omni-travel7`) complete **`137 / 137` (100%)** coverage of every canonical on-chain intent (`0` validation warnings), including live 384-d embeddings via `@cf/baai/bge-small-en-v1.5`.
- **Model Disclosure**: Evidence-grounded synthesis/review routes and Omni eval routers invoke Cloudflare Workers AI free-tier models (`@cf/meta/llama-3.1-8b-instruct-fast` with automatic `@cf/meta/llama-3.2-3b-instruct` failover, plus `@cf/baai/bge-small-en-v1.5` for embeddings) with deterministic fallback.

Full Sepolia receipts: [`miners/registered-miners.json`](miners/registered-miners.json).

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
| `7372` | `bc-s2p2-omni-nlp` | `TEXT_SUMMARIZATION_GENERAL, TEXT_GENERATION_GENERAL, CHAT_COMPLETION_GENERAL, CHATBOT_CONVERSATION_GENERAL, LANGUAGE_GENERATION_GENERAL, LANGUAGE_TRANSLATION_GENERAL, QUESTION_ANSWERING_GENERAL` | `0x3c465adc921f...` |
| `7373` | `bc-s2p2-omni-extract` | `CONTENT_EXTRACTION_GENERAL, KEYWORD_EXTRACTION_GENERAL, ENTITY_EXTRACTION_GENERAL, SEMANTIC_SIMILARITY_GENERAL, CONTENT_VERIFICATION_GENERAL, TEXT_AUTHENTICITY_CHECK_GENERAL` | `0xd7bc90db4087...` |
| `7374` | `bc-s2p2-omni-agent` | `TASK_COMPLETION_GENERAL, TASK_EXECUTION_QUALITY_GENERAL, LLM_OUTPUT_EVALUATION_GENERAL, AGENT_TASK_GENERAL, CUSTOMER_TICKET_RESOLUTION_GENERAL, SLA_COMPLIANCE_GENERAL` | `0xe06b79e2ca1c...` |
| `7375` | `bc-s2p2-omni-trust` | `URL_SAFE_GENERAL, PORT_SCAN_AUDIT_GENERAL, TRANSACTION_RISK_GENERAL, DOCUMENT_AUTHENTICITY_GENERAL, PRODUCT_AUTHENTICITY_GENERAL, SOCIAL_BOT_DETECTION_GENERAL, AI_TEXT_DETECTION_GENERAL, DEEPFAKE_DETECTION_GENERAL` | `0x5821f7be39c1...` |
| `7376` | `bc-s2p2-omni-ops` | `CREDIT_SCORE_VERIFY_GENERAL, TRAVEL_TRANSIT_LOCK_GENERAL, FARE_RULE_VERIFY_GENERAL, RETURN_POLICY_VERIFY_GENERAL, DELIVERY_WINDOW_VERIFY_GENERAL, DATACENTER_TELEMETRY_VERIFY_GENERAL, LIVE_SHELF_PRICE_GENERAL, OPTIMAL_EXECUTION_ROUTE_GENERAL` | `0xac18ead3ac13...` |
| `7377` | `bc-s2p2-omni-live` | `THREAT_IP_REPUTATION_GENERAL, B2B_IDENTITY_ENRICHMENT_GENERAL, GAME_RESULT_GENERAL, SPORTS_SCORE_GENERAL, NEWS_SEARCH_GENERAL, WEB_SEARCH_GENERAL, IMAGE_CAPTIONING_GENERAL, MEDIA_AUTHENTICITY_CHECK_GENERAL, IMAGE_VERIFICATION_GENERAL` | `0xfc836ffdb8a8...` |
| `7381` | `bc-s2p2-omni-realtime6` | `STORM_ALERT_GENERAL, EVENT_OUTCOME_RESOLUTION_GENERAL, GRID_POWER_PRICE_GENERAL, VESSEL_TELEMETRY_VERIFY_GENERAL, LIVE_PORT_CONGESTION_GENERAL, SENSOR_TELEMETRY_VERIFY_GENERAL` | `0x...` (in `registered-miners.json`) |
| `7382` | `bc-s2p2-omni-media5` | `EMBEDDING_GENERATION_GENERAL, TEXT_TO_SPEECH_GENERAL, SPEECH_TO_TEXT_GENERAL, SATELLITE_IMAGERY_ANALYSIS_GENERAL, MEDIA_FORENSIC_VERIFY_GENERAL` | `0x...` (in `registered-miners.json`) |
| `7383` | `bc-s2p2-omni-travel7` | `TWITTER_SEARCH_GENERAL, SHIP_RATE_ETA_GENERAL, PACKAGE_STATUS_GENERAL, HOTEL_AVAILABILITY_GENERAL, FLIGHT_AVAILABILITY_GENERAL, TRAVEL_DISRUPTION_GENERAL, VIDEO_VERIFICATION_GENERAL` | `0x...` (in `registered-miners.json`) |

---

## Track 02 — Evaluator Adapters (`1` Active Champion + `31` Pending Challengers)

All adapters target pinned foundation `minicheck-deberta-v3-large-512-with-ref-v1` (SHA-256 `ec915083f2861de46875bfafee1a9c93070d81d71a91cb22689a4adb4705b726`, `max_tokens=512`), pass double-run bit-exact verification via official `adapterexec`, and serve deterministically behind Cloudflare Named Tunnel `https://t2.sidecoo.com` with 32-slot concurrency and HTTP 200 chunked keepalive.

### Active On-Chain Champion
- **`#1825 IMAGE_CAPTIONING`** — `active / CHAMPION` (`22/27 = 81.48%` on live devnode head-to-head evaluation). Live permanent mirror of the identical bit-exact artifact: `https://t2.sidecoo.com/run/IMAGE_CAPTIONING`.

### Public-Benchmark Wave 5 Series (`https://t2.sidecoo.com/run/wave5r2_<FAMILY>`)
Trained and gated on open-licensed academic benchmarks (`0` Track 03 rows used; per-adapter Model Cards in [`adapters/wave5/`](adapters/wave5/)).

| Reg ID | Intent Family | Benchmark (License) | State | Base Test-A | Wave 5 Test-A | Model Card |
| --- | --- | --- | --- | ---: | ---: | --- |
| **`2213`** | `FACT_CHECK` | VitaminC (`CC BY-SA 3.0`, `wave5r2`) | `pending` | `52.25%` | **`94.25%`** | [`MODEL_CARD`](adapters/wave5/FACT_CHECK.MODEL_CARD.md) |
| **`2214`** | `CONTENT_VERIFICATION` | VitaminC (`CC BY-SA 3.0`, `wave5r2`) | `pending` | `79.25%` | **`96.50%`** | [`MODEL_CARD`](adapters/wave5/CONTENT_VERIFICATION.MODEL_CARD.md) |
| **`2175`** | `TEXT_CLASSIFICATION` | AG News + DBpedia-14 (`CC BY-SA 3.0`, `wave5r2`, live `15/15` verified) | `pending` | `66.50%` | **`96.25%`** | [`MODEL_CARD`](adapters/wave5/TEXT_CLASSIFICATION.MODEL_CARD.md) |

### High-Gain Hard-Domain Series (`#2093–#2094, #2102, #2122, #2131, #2134–#2137`, `https://t2.sidecoo.com`)
Trained with official PEFT LoRA-v2 (`rank=8, alpha=16`, `0%` Track 03 reuse) on symmetric `--check-data`-passing hard domain pairs, gated on unseen held-out accuracy gain, 70-pair cross-domain natural Q&A preservation, and live bit-exact `adapterexec` scoring:

| Reg ID | Intent Family | State | Unseen Hard Test (Base → Tuned) | 70-Pair Natural Guard | Live `adapterexec` Probe | Verification |
| --- | --- | --- | --- | --- | --- | --- |
| **`2093`** | `CODE_GENERATION` | `pending` | `79.0%` → **`99.0%` (`+20.0%`)** | **`68/70` (`97.1%`, `0` drop)** | **`10/10` (`bit_exact`)** | [`verify.json`](adapters/hard_v3/hv3_CODE_GENERATION.verify.json) |
| **`2094`** | `VULNERABILITY_TRIAGE` | `pending` | `74.0%` → **`100.0%` (`+26.0%`)** | **`67/70` (`95.7%`, `1` drop)** | **`10/10` (`bit_exact`)** | [`verify.json`](adapters/hard_v3/hv3_VULNERABILITY_TRIAGE.verify.json) |
| **`2102`** | `LOAN_INTEREST_RATE_QUOTE` | `pending` | `74.0%` → **`100.0%` (`+26.0%`)** | **`68/70` (`97.1%`, `0` drop)** | **`10/10` (`bit_exact`)** | [`verify.json`](adapters/hard_v3/hv3_LOAN_INTEREST_RATE_QUOTE.verify.json) |
| **`2122`** | `URL_SCAN` | `pending` | `53.0%` → **`100.0%` (`+47.0%`)** | **`68/70` (`97.1%`, `0` drop)** | **`15/15` (`bit_exact`)** | [`verify.json`](adapters/hard_v3/hv4_URL_SCAN.verify.json) |
| **`2131`** | `GAME_RESULT` | `pending` | `71.0%` → **`100.0%` (`+29.0%`)** | **`68/70` (`97.1%`, `0` drop)** | **`14/15` (`bit_exact`)** | [`verify.json`](adapters/hard_v3/hv5_GAME_RESULT.verify.json) |
| **`2134`** | `ROUTE_ETA` | `pending` | `50.0%` → **`100.0%` (`+50.0%`)** | **`69/70` (`98.6%`, `+1` gain)** | **`15/15` (`+7.37`, `bit_exact`)** | [`verify.json`](adapters/hard_v3/hv5b_ROUTE_ETA.verify.json) |
| **`2135`** | `MINING_HASHPRICE_VERIFY` | `pending` | `96.0%` → **`100.0%` (`margin 0.003→0.995`)** | **`67/70` (`95.7%`, `1` drop)** | **`14/15` (`+6.42`, `bit_exact`)** | [`verify.json`](adapters/hard_v3/hv5b_MINING_HASHPRICE_VERIFY.verify.json) |
| **`2136`** | `LIQUIDITY_DEPTH_VERIFY` | `pending` | `59.0%` → **`100.0%` (`+41.0%`)** | **`68/70` (`97.1%`, `0` drop)** | **`14/15` (`+6.83`, `bit_exact`)** | [`verify.json`](adapters/hard_v3/hv5b_LIQUIDITY_DEPTH_VERIFY.verify.json) |
| **`2137`** | `SOCIAL_BOT_DETECTION` | `pending` | `50.0%` → **`100.0%` (`+50.0%`)** | **`69/70` (`98.6%`, `+1` gain)** | **`15/15` (`+9.70`, `bit_exact`)** | [`verify.json`](adapters/hard_v3/hv5b_SOCIAL_BOT_DETECTION.verify.json) |

### Permanent-Endpoint Domain Challengers (`#2072–#2090`, `https://t2.sidecoo.com`)
19 additional bit-exact `lora-v2` challengers trained with symmetric 50/50 `--check-data`-passing corpora (`0%` Track 03 overlap), queued on devnode across uncovered and target families:
- **`#2072–#2077`**: `PLAGIARISM_DETECTION`, `PORT_SCAN_AUDIT`, `CODE_PATCH_VERIFY`, `SANCTIONS_SCREENING_MATCH`, `FRAUD_RISK`, `CORPORATE_REGISTRY_LOOKUP`.
- **`#2078–#2081`**: `COMMERCE_PURCHASE_VERIFY`, `CARRIER_SERVICEABILITY`, `RETURN_POLICY_VERIFY`, `SHIP_RATE_ETA`.
- **`#2082–#2090`**: `CLOUD_RESOURCE_USAGE`, `CREDIT_SCORE_VERIFY`, `TELEGRAPH_KNOWLEDGE`, `THREAT_INTELLIGENCE`, `ONCHAIN_TX_LOOKUP`, `MEDIA_FORENSIC_VERIFY`, `SATELLITE_IMAGERY_ANALYSIS`, `CRYPTO_TRANSFER_VERIFY`, `DNS_RECORD_LOOKUP`.

Full Keccak-256 and Sepolia receipts: [`adapters/registered-adapters.json`](adapters/registered-adapters.json).

---

## Track 03 — Evaluation Pool (`4,660` Live Eligible/Admitted · Only `142/142` 100% Catalog Coverage)

- **Only Full-Catalog Coverage on Devnode**: **`4,660` active (`eligible` + `admitted`) rows across all `142/142` canonical intents (100% coverage)** — **`+51` more covered intents than the #1 volume pool (`91` intents)** and **`+110` more than the #3 pool (`32` intents)**, with all **`4,660/4,660` submitted on Anjoman** (`7,091` total submitted on devnode; `1,992` quarantine, `429` rejected, `10` superseded), including 35 keyless `truth_source` YAMLs and 4 unlocked `<3`-submitter pools.
- **Curated Primary Set ([`track3/CURATED-CLAIM.md`](track3/CURATED-CLAIM.md))**: **`4,158` active eligible/admitted rows** from length-balanced and anti-shortcut batches (Waves 4–11), including **`2,059` strict anti-shortcut core rows** (Waves 7–11, `0.00%` `chosen == truth`).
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

*Submission hygiene: Retired/superseded registrations withdrawn from Anjoman — Miners: `#6611, #6626, #6743, #6749, #6802, #6891, #7093, #7094, #7095, #7097, #7098, #7101, #7103, #7105, #7106, #7107, #7113, #7114`; Adapters: `#1824, #1826, #1827, #1835, #1836, #1837, #1838, #1893, #1894, #1895, #1896, #1897, #1940, #1966, #1972, #1973, #1978`. Full cross-track isolation and dataset audit details are in [`INTEGRITY.md`](INTEGRITY.md).*
