# Telegraph Protocol — Season II Part 2 (`boowenchen`)

Unified, end-to-end verifiable open-source submission spanning **Track 01 (Miners)**, **Track 02 (Evaluator Adapters)**, and **Track 03 (Evaluation Pool Material)** for **Telegraph Protocol Season II · Part 2** on Ethereum Sepolia (`chainId: 11155111`).

- **Submitter Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **GitHub / Discord**: [`boowenchen`](https://github.com/boowenchen) · Discord `bowen0715`
- **Live Miner Edge Runtime (88 routes + `/health`; 84 active Anjoman submissions, 5 zero-source shells withdrawn)**: `https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev`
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
| **Track 01 · Breadth & Distinct Public APIs (40%)** | **84 active Anjoman Miner submissions** (`89` registered on-chain `#6597–#7114`; **5 zero-source private-API shells `#7093, #7098, #7104, #7109, #7110` proactively withdrawn**; live devnode snapshot `63 active / 16 pending / 10 rejected`, `0 disqualified`; 15 YAMLs updated on-chain to fix official scoring fields & natural-language params): [`miners/`](miners/), [`miners/registered-miners.json`](miners/registered-miners.json), [`worker/index.js`](worker/index.js) |
| **Track 01 · Reliability, Latency, Anti-Fabrication & Model Disclosure (20%)** | **89/89** edge routes (`88` miners + `/health`) + **14/14 adversarial anti-fabrication probes PASS** (all calculator/verifier routes strictly return `UNVERIFIED` with `confidence <= 0.25` when inputs are omitted — never fabricating carrier/stock/policy verdicts). **Model Disclosure**: 4 judgment routes (`/m/wiki-factcheck`, `/m/biomed-pubmed`, `/m/epmc-synthesis`, `/m/code-review`) use Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fast`, free tier) strictly for evidence-grounded synthesis *after* authoritative retrieval/static analysis, with automatic deterministic fallback. |
| **Track 01 · Live Consumption & MCP (10% + Mandatory)** | **4 distinct UTC dates** (`2026-12-20`, `2026-12-21`, `2026-12-22`, `2026-12-24 UTC`) redacted wallet-escrow transcripts (`@telegraphprotocol/telegraph-protocol-mcp@latest` `v2.4.4`, `$10` Sepolia test USDC escrow; Day 4 honestly reports `8/9` calls OK prior to PO param fix): [`mcp-evidence/`](mcp-evidence/) |
| **Track 02 · Live On-Chain Champion & Permanent-Endpoint Fleet (40%)** | **Live On-Chain Champion `#1825 IMAGE_CAPTIONING` (`22/27 = 81.48%`, dethroned incumbent; original quick-tunnel URL expired — live permanent mirror at `https://t2.sidecoo.com/run/IMAGE_CAPTIONING`)** + **24 active pending challengers on `https://t2.sidecoo.com`** (`5` Wave 5 public-benchmark `#1955, #1958, #1966, #1972, #1973` + `6` Stage 1 `#2072–#2077` + `4` NO_CHAMP `#2078–#2081` + `9` Stage 2B `#2082–#2090`). **Honest Withdrawals**: `#1940 GRAMMAR_SPELL_CHECK` (rejected `0/15` on devnode) and `#1978 FRAUD_DETECTION` (`1/10` on independent natural-format probe) have both been withdrawn from Anjoman. |
| **Track 02 · Reproducibility & Foundation Hygiene (15%)** | Pinned foundation `ec915083f2861de46875bfafee1a9c93070d81d71a91cb22689a4adb4705b726` (never redistributed); full training, benchmark & audit code [`track2/train_wave5_lora.py`](track2/train_wave5_lora.py), [`track2/wave5_dataset_audit.json`](track2/wave5_dataset_audit.json), per-adapter Model Cards in [`adapters/wave5/`](adapters/wave5/) |
| **Track 03 · Coverage, Quality & Self-Audited Claim (40% + 40%)** | **`4,649` live `eligible` rows across `137` intents** (`7,048` total submitted; `1,975 quarantine`, `414 rejected`, `10 superseded`; `5` submitted intents currently have `0` eligible rows and are not claimed). **Self-Audited Primary Claim: `4,147` verified `eligible` rows** (`2,048` strict anti-shortcut core rows in Waves 7–9), proactively excluding `502` legacy Day-1 Wave 1–3 rows with early length skew: [`track3/CURATED-CLAIM.md`](track3/CURATED-CLAIM.md) · [`track3/curated_claim.json`](track3/curated_claim.json) · [`track3/shortcut_audit.json`](track3/shortcut_audit.json) |
| **Cross-Track Anti-Contamination & Integrity (20%)** | Zero Track 03 reuse in Track 02 Wave 5; automated cross-track dedup, fail-closed negative-result reporting, and shortcut audits: [`INTEGRITY.md`](INTEGRITY.md) |

---

## Track 01 — Miners / Providers (89 Registered On-Chain · 84 Active Anjoman Submissions · 5 Zero-Source Shells Withdrawn)

89 miners are registered on Sepolia (`#6597–#6631, #6739–#6750, #6799–#6810, #6885–#6892, #7093–#7114`), hosted on Cloudflare Workers (`worker/index.js`, `89/89` HTTP 200 smoke PASS, `14/14` adversarial anti-fabrication probes PASS), priced at the `$0.01` test USDC floor. Live devnode status snapshot as of `2026-12-24 UTC`: **`63 active / 16 pending / 10 rejected`** (`0 disqualified`).

- **Proactive Self-Audit & Withdrawals (`2026-12-24`)**: Five Wave 5 miners that require private carrier/retailer/WMS/BMS APIs (`#7093 dc-telemetry`, `#7098 package-status`, `#7104 kyc-liveness`, `#7109 sku-stock`, `#7110 warehouse-inv`) have been **withdrawn from our Anjoman submissions** (`84` active entries remain), and all deterministic verifier routes have been hardened so bare queries without numeric/factual inputs strictly return `UNVERIFIED` (`confidence <= 0.25`) rather than fabricating positive verdicts.
- **Official Scoring-Field & Natural-Language Upgrades (`2026-12-24`)**: 15 miners (`#6887, #6889, #6891, #7096, #7099, #7101, #7102, #7103, #7113, #7114, #6628, #6740, #6799, #6615, #6810`) were updated on-chain (`updateMiner()`) with exact devnode official scoring fields (`market_cap_usd`, `risk_score`, `verified`, `valid`, `serviceable`, `locked`, `refundable`, `return_window_days`, `transit_days_max`), US Treasury OFAC SDN + Chainalysis + UN sanctions screening, FIRST EPSS + CISA KEV CVE triage, and optional natural-language parameters.
- **Model & Cost Disclosure**: 84 routes are pure zero-key public-API or deterministic math/rules verifiers; 4 judgment routes (`/m/wiki-factcheck`, `/m/biomed-pubmed`, `/m/epmc-synthesis`, `/m/code-review`) additionally invoke Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fast`, free tier `10,000 neurons/day`) strictly to synthesize/verify against retrieved authoritative evidence, falling back automatically to deterministic output if unbound or quota-limited.

Full receipts: [`miners/registered-miners.json`](miners/registered-miners.json).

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
| `7093` | `bc-s2p2-dc-telemetry` | `DATACENTER_TELEMETRY_VERIFY_GENERAL` *(withdrawn from Anjoman)* | `0x7d16b1c38802...` |
| `7094` | `bc-s2p2-code-gen` | `CODE_GENERATION_GENERAL` | `0x9d0efc68ccb6...` |
| `7095` | `bc-s2p2-deepfake-detect` | `DEEPFAKE_DETECTION_GENERAL` | `0x56fe48e3b3f0...` |
| `7096` | `bc-s2p2-carrier-service` | `CARRIER_SERVICEABILITY_GENERAL` | `0xd50d08d547ee...` |
| `7097` | `bc-s2p2-credit-verify` | `CREDIT_SCORE_VERIFY_GENERAL` | `0xfa9f006797cd...` |
| `7098` | `bc-s2p2-package-status` | `PACKAGE_STATUS_GENERAL` *(withdrawn from Anjoman)* | `0xf12c2eb1cf35...` |
| `7099` | `bc-s2p2-payment-verify` | `PAYMENT_METHOD_VERIFY_GENERAL` | `0x4e6751c20a0a...` |
| `7100` | `bc-s2p2-sc-audit` | `SMART_CONTRACT_AUDIT_GENERAL` | `0x43672157f2d4...` |
| `7101` | `bc-s2p2-transit-lock` | `TRAVEL_TRANSIT_LOCK_GENERAL` | `0xad9921237a19...` |
| `7102` | `bc-s2p2-commerce-verify` | `COMMERCE_PURCHASE_VERIFY_GENERAL` | `0x8caa499800a0...` |
| `7103` | `bc-s2p2-fare-rules` | `FARE_RULE_VERIFY_GENERAL` | `0x19bebbffc801...` |
| `7104` | `bc-s2p2-kyc-liveness` | `KYC_BIOMETRIC_LIVENESS_GENERAL` *(withdrawn from Anjoman)* | `0x2e8e05f427a9...` |
| `7105` | `bc-s2p2-media-auth` | `MEDIA_AUTHENTICITY_CHECK_GENERAL, MEDIA_FORENSIC_VERIFY_GENERAL` | `0x34ac18116d95...` |
| `7106` | `bc-s2p2-port-audit` | `PORT_SCAN_AUDIT_GENERAL` | `0x47fe85d6536a...` |
| `7107` | `bc-s2p2-entity-extract` | `ENTITY_EXTRACTION_GENERAL` | `0x974e26149fda...` |
| `7108` | `bc-s2p2-shipment-risk` | `SHIPMENT_DELAY_RISK_GENERAL` | `0x03426ff479c8...` |
| `7109` | `bc-s2p2-sku-stock` | `SKU_IN_STOCK_GENERAL` *(withdrawn from Anjoman)* | `0x7d49abcdd8d4...` |
| `7110` | `bc-s2p2-warehouse-inv` | `WAREHOUSE_INVENTORY_GENERAL` *(withdrawn from Anjoman)* | `0xb235bdb2da78...` |
| `7111` | `bc-s2p2-uptime-monitor` | `SERVER_UPTIME_MONITOR_GENERAL` | `0x1511f05b014d...` |
| `7112` | `bc-s2p2-api-health` | `API_HEALTH_CHECK_GENERAL` | `0x3e3e3bbb1136...` |
| `7113` | `bc-s2p2-return-policy` | `RETURN_POLICY_VERIFY_GENERAL` | `0x657885c3d796...` |
| `7114` | `bc-s2p2-delivery-window` | `DELIVERY_WINDOW_VERIFY_GENERAL` | `0xaa46c8965040...` |

---

## Track 02 — Evaluator Adapters (1 Live On-Chain Champion + 24 Active Permanent-Endpoint Challengers on `t2.sidecoo.com`)

All adapters target pinned foundation `minicheck-deberta-v3-large-512-with-ref-v1` (SHA-256 `ec915083f2861de46875bfafee1a9c93070d81d71a91cb22689a4adb4705b726`, `max_tokens=512`), are double-scored bit-exact via official `adapterexec`, and run behind HTTP 200 chunked RFC-8259 keepalive HTTPS.

### Live On-Chain Champion
- **`#1825 IMAGE_CAPTIONING`** — **`active / CHAMPION`** (`22/27 = 81.48%`, promoted on live devnode head-to-head evaluation, dethroning the incumbent champion).
  - *Endpoint Disclosure*: `#1825` was originally registered on Dec 21 with an ephemeral `trycloudflare.com` quick-tunnel URL (`spine-retailer-survive-rent.trycloudflare.com`), which has since expired. The identical bit-exact `.safetensors` artifact is permanently hosted for judge re-testing at `https://t2.sidecoo.com/run/IMAGE_CAPTIONING`.

### Wave 5 Public-Benchmark Series (`https://t2.sidecoo.com/run/wave5_<FAMILY>`)
Trained exclusively on open-licensed human-annotated benchmarks (**0 Track 03 rows used**). Note: benchmark gains below reflect structured public-benchmark formats (`VitaminC`, `RAID`, `AG News`, `Phishing URL`) where raw foundation scores lower than on natural Q&A; two families (`#1940 GRAMMAR_SPELL_CHECK`, rejected `0/15` on devnode due to BLiMP inversion, and `#1978 FRAUD_DETECTION`, which scored `1/10` on an independent natural-format probe due to instruction-style `truth`) have been **honestly withdrawn from Anjoman**. Three additional families (`FINANCIAL_DATA`, `CHAT_COMPLETION`, `CODE_GENERATION`) were held back pre-submission under our frozen gate ([`track2/WAVE5-REPORT.md`](track2/WAVE5-REPORT.md)).

| Reg ID | Intent Family | Open Benchmark (License) | Status | Base Test-A | Wave 5 Test-A | Model Card |
| --- | --- | --- | --- | ---: | ---: | --- |
| `1940` | `GRAMMAR_SPELL_CHECK` | BLiMP (`CC BY 4.0`) | **Rejected (0/15) · Withdrawn** | `35.75%` | `84.75%` | [`MODEL_CARD`](adapters/wave5/GRAMMAR_SPELL_CHECK.MODEL_CARD.md) |
| **`1955`** | `FACT_CHECK` | VitaminC (`CC BY-SA 3.0`) | `pending` | `52.25%` | **`94.25%`** | [`MODEL_CARD`](adapters/wave5/FACT_CHECK.MODEL_CARD.md) |
| **`1958`** | `CONTENT_VERIFICATION` | VitaminC (`CC BY-SA 3.0`) | `pending` | `79.25%` | **`96.50%`** | [`MODEL_CARD`](adapters/wave5/CONTENT_VERIFICATION.MODEL_CARD.md) |
| **`1966`** | `AI_TEXT_DETECTION` | RAID (`MIT`, ACL 2024) | `pending` | `37.50%` | **`93.50%`** | [`MODEL_CARD`](adapters/wave5/AI_TEXT_DETECTION.MODEL_CARD.md) |
| **`1972`** | `TEXT_CLASSIFICATION` | AG News + DBpedia-14 (`CC BY-SA 3.0`) | `pending` | `66.50%` | **`96.25%`** | [`MODEL_CARD`](adapters/wave5/TEXT_CLASSIFICATION.MODEL_CARD.md) |
| **`1973`** | `URL_SCAN` | Phishing URL (`CC BY 4.0`) | `pending` | `47.00%` | **`94.00%`** | [`MODEL_CARD`](adapters/wave5/URL_SCAN.MODEL_CARD.md) |
| `1978` | `FRAUD_DETECTION` | Enron Email + UCI SMS (`CC BY 4.0`) | **Withdrawn (audit 1/10)** | `44.75%` | `95.25%` | [`MODEL_CARD`](adapters/wave5/FRAUD_DETECTION.MODEL_CARD.md) |

### Additional Permanent-Endpoint Challengers Queued on Devnode (`https://t2.sidecoo.com`)
19 additional bit-exact verified `lora-v2` challengers served 24/7 via Cloudflare Named Tunnel `https://t2.sidecoo.com` (*transparency note*: on clean natural-format validation sets, these gentle-PEFT adapters currently match raw foundation `40/40` / `120/120` with small margin deltas rather than proven flipped-pair gains over foundation):
- **6 Permanent Verified PK & No-Champion Challengers (`#2072–#2077`)**: `PLAGIARISM_DETECTION`, `PORT_SCAN_AUDIT`, `CODE_PATCH_VERIFY`, `SANCTIONS_SCREENING_MATCH`, `FRAUD_RISK`, `CORPORATE_REGISTRY_LOOKUP`.
- **4 Pre-Trained No-Champion Adapters (`#2078–#2081`)**: `COMMERCE_PURCHASE_VERIFY`, `CARRIER_SERVICEABILITY`, `RETURN_POLICY_VERIFY`, `SHIP_RATE_ETA`.
- **9 Stage 2B Gentle Official PEFT (`#1825` Recipe) Adapters (`#2082–#2090`)**: 5 no-champion families (`CLOUD_RESOURCE_USAGE`, `CREDIT_SCORE_VERIFY`, `TELEGRAPH_KNOWLEDGE`, `THREAT_INTELLIGENCE`, `ONCHAIN_TX_LOOKUP`) + 4 low-score soft-champion targets (`MEDIA_FORENSIC_VERIFY`, `SATELLITE_IMAGERY_ANALYSIS`, `CRYPTO_TRANSFER_VERIFY`, `DNS_RECORD_LOOKUP`), all passing `--check-data` with 0% Track 03 reuse. Two rival challengers (`CONTRACT_OBLIGATION_AUDIT`, `DELIVERY_WINDOW_VERIFY`) were held back after head-to-head margin comparison against incumbents `#1798`/`#1709`.

Full Keccak-256 & tx receipts: [`adapters/registered-adapters.json`](adapters/registered-adapters.json).

---

## Track 03 — Evaluation Pool Material (`4,649` Live `eligible` · `4,147` Self-Audited Claim)

- **Live Devnode Readback (`2026-12-24 UTC`)**: **`7,048` total submitted** -> **`4,649` live `eligible` across `137` intents**, `1,975 quarantine`, `414 rejected` (`5.87%`), `10 superseded`. Wave 9 (`2026-12-24`, `192` rows) currently stands at `58 eligible / 120 quarantine / 14 rejected`.
- **Honest Zero-Eligible Disclosure**: `5` of our `142` submitted intents currently have `0` live `eligible` rows (`CLOUD_RESOURCE_USAGE_GENERAL`, `ENTITY_EXTRACTION_GENERAL`, `FX_NOW_EUR`, `PORT_SCAN_AUDIT_GENERAL`, `THREAT_INTELLIGENCE_INDICATOR`) and are **explicitly not claimed**.
- **Self-Audited Curated Claim ([`track3/CURATED-CLAIM.md`](track3/CURATED-CLAIM.md))**: Rather than claiming every devnode row, we proactively exclude `502` legacy Day-1 Wave 1–3 rows (early verbosity skew `72.7–99.2%`) plus all non-eligible rows, resulting in a **Primary Self-Audited Claim of `4,147` verified `eligible` rows** (`2,048` strict anti-shortcut core rows in Waves 7–9 with `0.00%` `chosen == truth`).
- **Transparent Shortcut Distribution ([`track3/shortcut_audit.json`](track3/shortcut_audit.json))**: The pooled `ref-overlap` figure (`~45.2%`) reflects two opposite-direction wave regimes—Waves 1–6 (`80.5–98.3%` direct factual overlap) and Waves 7–8 Goldilocks (`4.4–17.4%` anti-shortcut paraphrase)—plus balanced Wave 9 (`~42.2%`). Zero raw prompts, truth, chosen, or rejected strings are published anywhere in this repository.
- **Verification Files**: [`track3/CURATED-CLAIM.md`](track3/CURATED-CLAIM.md) · [`track3/curated_claim.json`](track3/curated_claim.json) · [`track3/inventory.json`](track3/inventory.json) · [`track3/PROVENANCE.md`](track3/PROVENANCE.md) · [`track3/shortcut_audit.json`](track3/shortcut_audit.json) · [`INTEGRITY.md`](INTEGRITY.md)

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

# Live edge smoke-check (88 miner routes + /health)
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
