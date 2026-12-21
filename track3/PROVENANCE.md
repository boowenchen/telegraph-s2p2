# Track 03 — Evaluation Pool Provenance & Quality Card (`boowenchen`)

> **Generated at**: `2026-12-21T17:39:31Z`  
> **Submitter Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`  
> **Live Readback**: `https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x4cdee4ce5a3fe761cf2b9bdffaf650476557b95b&limit=200`

---

## 1. Aggregate Quality Summary

| Metric | Live Value |
| --- | --- |
| Total rows submitted on Devnode | **`2,124`** |
| **Active rows (`eligible` + `admitted`)** | **`2,118`** (`1366` eligible + `752` admitted) |
| Rejected rows | **`3`** (**`0.14%`** rejection rate) |
| **Distinct canonical intents covered** | **`112`** |
| `<3`-submitter blocked pools unlocked | **4** (`CREDIT_SCORE_VERIFY_GENERAL`, `EMBEDDING_GENERATION_GENERAL`, `DOCUMENT_AUTHENTICITY_GENERAL`, `RESEARCH_SYNTHESIS_GENERAL`) |
| Wave 4 length balance (`len(chosen) > len(rejected)`) | **`432 / 864` (`50.0%` exact `9/18` per intent across all 48 new intents)** |
| Raw prompts / truth / chosen / rejected leaked | **`0`** (strictly non-raw `row_hash` inventory in [`inventory.json`](inventory.json)) |

---

## 2. Offline Pre-Upload Quality Gates (Enforced on Every Batch)

1. **Authoritative Public Provenance**: Every `preference_pair` carries a non-empty `truth` field and an official `http(s)` `provenance.source_url` (RFCs, NIST, ISO, W3C, SEC, OWASP, IATA, official protocol/API documentation). Forbidden `source_kind` tags (`llm`, `synthetic`, `generated`, `model`) are blocked offline.
2. **Shortcut & Verbosity Elimination**: Wave 4 pairs enforce exact `50/50` length parity (`9/18` chosen-longer vs `9/18` rejected-longer in every single intent) with single-detail factual/numerical/policy contrast so neither surface length nor formatting acts as a giveaway.
3. **Near-Duplicate Prevention**: Pairwise token-set Jaccard similarity is bounded strictly below `0.78` offline (Wave 4 maximum `0.714`, median `< 0.24`), achieving **`0` duplicate / `0` rejected** rows across all 864 Wave 4 uploads (`100.0%` admission).
4. **Anti-Contamination**: Cross-track audit in [`../INTEGRITY.md`](../INTEGRITY.md) verifies **`0` exact** and **`0` near-duplicate** overlaps between Track 02 training corpora and Track 03 eval-pool rows.

---

## 3. Per-Intent Provenance Matrix (112 Canonical Intents)

| Canonical Intent | Active Rows | Label Kind(s) | Chosen > Rejected | Authoritative Public Source Domains |
| --- | ---: | --- | --- | --- |
| `ACADEMIC_SEARCH_GENERAL` | `23` | `preference_pair` | 23/23 (100%) | `doi.org` |
| `AGENT_TASK_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `csrc.nist.gov`, `datatracker.ietf.org`, `docs.python.org`, `genai.owasp.org` (+9 more) |
| `AI_TEXT_DETECTION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `arxiv.org`, `c2pa.org`, `www.nature.com`, `www.nist.gov` |
| `ASSET_RESERVE_ATTESTATION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `developers.circle.com`, `docs.chain.link`, `eips.ethereum.org`, `l2beat.com` (+8 more) |
| `B2B_IDENTITY_ENRICHMENT_GENERAL` | `36` | `preference_pair` | 9/18 (50%) | `api.gleif.org`, `apps.irs.gov`, `data.sec.gov`, `developer.company-information.service.gov.uk` (+4 more) |
| `CARRIER_SERVICEABILITY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `ofac.treasury.gov`, `pe.usps.com`, `vat-one-stop-shop.ec.europa.eu`, `www.dhl.com` (+7 more) |
| `CHAT_COMPLETION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `cheatsheetseries.owasp.org`, `chem.libretexts.org`, `csrc.nist.gov`, `docs.python.org` (+10 more) |
| `CODE_GENERATION_GENERAL` | `18` | `preference_pair` | 18/18 (100%) | `developer.mozilla.org`, `doc.rust-lang.org`, `docs.openzeppelin.com`, `docs.python.org` (+4 more) |
| `CODE_PATCH_VERIFY_GENERAL` | `20` | `preference_pair` | 17/20 (85%) | `cwe.mitre.org`, `developer.mozilla.org`, `docs.openzeppelin.com`, `docs.python.org` (+6 more) |
| `CODE_REVIEW_GENERAL` | `34` | `preference_pair` | 16/16 (100%) | `datatracker.ietf.org`, `developer.mozilla.org`, `docs.docker.com`, `docs.openzeppelin.com` (+8 more) |
| `COMMERCE_PURCHASE_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `developer.apple.com`, `developer.paypal.com`, `developers.circle.com`, `docs.stripe.com` (+7 more) |
| `CONTENT_EXTRACTION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `defillama.com`, `eips.ethereum.org`, `json-schema.org`, `nginx.org` (+11 more) |
| `CONTENT_MODERATION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `988lifeline.org`, `developers.google.com`, `docs.github.com`, `ico.org.uk` (+9 more) |
| `CONTENT_VERIFICATION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `c2pa.org`, `csrc.nist.gov`, `docs.github.com`, `docs.npmjs.com` (+8 more) |
| `CONTRACT_OBLIGATION_AUDIT_GENERAL` | `36` | `preference_pair` | 9/18 (50%) | `gdpr-info.eu`, `www.aicpa-cima.com`, `www.bls.gov`, `www.law.cornell.edu` (+1 more) |
| `CORPORATE_REGISTRY_LOOKUP_GENERAL` | `16` | `preference_pair` | 14/16 (88%) | `search.gleif.org` |
| `CREDIT_SCORE_VERIFY_GENERAL` | `16` | `preference_pair` | 16/16 (100%) | `ratings.moodys.com`, `www.bis.org`, `www.consumerfinance.gov`, `www.dnb.com` (+4 more) |
| `CROSS_CHAIN_STATE_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `bitcoin.org`, `docs.layerzero.network`, `docs.optimism.io`, `docs.soliditylang.org` (+8 more) |
| `CRYPTO_PRICE_USD` | `3` | `truth_source` | truth_source | `public-standards / devnode-attested` |
| `CRYPTO_YIELD_RATE_GENERAL` | `36` | `preference_pair` | 9/18 (50%) | `defillama.com`, `docs.aave.com`, `docs.compound.finance`, `docs.eigenlayer.xyz` (+9 more) |
| `CURRENCY_EXCHANGE_CONVERT` | `1` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `CUSTOMER_TICKET_RESOLUTION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `gdpr-info.eu`, `pages.nist.gov`, `sre.google`, `www.atlassian.com` (+4 more) |
| `CVE_LOOKUP_CVSS` | `1` | `truth_source` | truth_source | `public-standards / devnode-attested` |
| `DATACENTER_TELEMETRY_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `ghgprotocol.org`, `uptimeinstitute.com`, `www.ashrae.org`, `www.dmtf.org` (+5 more) |
| `DEEPFAKE_DETECTION_GENERAL` | `10` | `preference_pair` | 10/10 (100%) | `c2pa.org`, `www.asvspoof.org`, `www.iso.org`, `www.nist.gov` |
| `DELIVERY_WINDOW_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `schema.org`, `www.amazon.com`, `www.fedex.com`, `www.freightwaves.com` (+6 more) |
| `DNS_RECORD_LOOKUP_GENERAL` | `12` | `preference_pair` | 3/18 (17%) | `dns.google` |
| `DOCUMENT_AUTHENTICITY_GENERAL` | `36` | `preference_pair` | 9/18 (50%) | `esignature.ec.europa.eu`, `helpx.adobe.com`, `icis.corp.delaware.gov`, `opentimestamps.org` (+11 more) |
| `EMAIL_SECURITY_GENERAL` | `31` | `preference_pair` | 5/17 (29%) | `dns.google` |
| `EMBEDDING_GENERATION_GENERAL` | `15` | `preference_pair` | 15/15 (100%) | `arxiv.org`, `github.com`, `huggingface.co`, `platform.openai.com` (+3 more) |
| `EVENT_OUTCOME_RESOLUTION_GENERAL` | `36` | `preference_pair` | 9/18 (50%) | `blog.ethereum.org`, `docs.github.com`, `docs.polymarket.com`, `docs.uma.xyz` (+11 more) |
| `FACT_CHECK_GENERAL` | `13` | `preference_pair` | 13/13 (100%) | `pubchem.ncbi.nlm.nih.gov` |
| `FARE_RULE_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `europa.eu`, `smart-ex.jp`, `www.atpco.net`, `www.eurostar.com` (+3 more) |
| `FINANCIAL_DATA_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `fred.stlouisfed.org`, `www.finra.org`, `www.investopedia.com`, `www.investor.gov` (+2 more) |
| `FLIGHT_AVAILABILITY_GENERAL` | `12` | `preference_pair` | 12/12 (100%) | `europa.eu`, `www.frankfurt-airport.com`, `www.iata.org`, `www.jfkairport.com` (+1 more) |
| `FRAUD_DETECTION_GENERAL` | `14` | `preference_pair` | 14/14 (100%) | `developers.circle.com`, `docs.github.com`, `docs.uniswap.org`, `eips.ethereum.org` (+6 more) |
| `FRAUD_RISK_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `docs.stripe.com`, `ofac.treasury.gov`, `owasp.org`, `usa.visa.com` (+4 more) |
| `GAME_RESULT_GENERAL` | `35` | `preference_pair` | 9/18 (50%) | `copaamerica.com`, `lolesports.com`, `olympics.com`, `worldchampionship.fide.com` (+12 more) |
| `GAS_PRICE_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `docs.arbitrum.io`, `docs.optimism.io`, `docs.polygon.technology`, `eips.ethereum.org` (+5 more) |
| `GRID_POWER_PRICE_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `climate.ec.europa.eu`, `www.caiso.com`, `www.eia.gov`, `www.epexspot.com` (+5 more) |
| `HOTEL_AVAILABILITY_GENERAL` | `12` | `preference_pair` | 12/12 (100%) | `www.ada.gov`, `www.ahla.com`, `www.consumerfinance.gov`, `www.ftc.gov` (+5 more) |
| `IMAGE_VERIFICATION_GENERAL` | `16` | `preference_pair` | 15/16 (94%) | `c2pa.org`, `exiftool.org`, `learn.microsoft.com`, `www.bellingcat.com` (+3 more) |
| `INVOICE_LEDGER_RECONCILE_GENERAL` | `24` | `preference_pair` | 24/24 (100%) | `www.ifrs.org` |
| `IP_GEOLOCATION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `developer.mozilla.org`, `developers.cloudflare.com`, `developers.google.com`, `geoip.starlinkisp.net` (+6 more) |
| `KYC_BIOMETRIC_LIVENESS_GENERAL` | `8` | `preference_pair` | 8/8 (100%) | `pages.nist.gov`, `www.ibeta.com`, `www.iso.org`, `www.nist.gov` |
| `LANGUAGE_GENERATION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `arxiv.org`, `developers.google.com`, `huggingface.co`, `keepachangelog.com` (+3 more) |
| `LANGUAGE_TRANSLATION_GENERAL` | `33` | `preference_pair` | 9/18 (50%) | `dle.rae.es`, `jisho.org`, `krdict.korean.go.kr`, `michaelis.uol.com.br` (+9 more) |
| `LIQUIDITY_DEPTH_VERIFY_GENERAL` | `36` | `preference_pair` | 9/18 (50%) | `docs.1inch.io`, `docs.balancer.fi`, `docs.cow.fi`, `docs.curve.fi` (+4 more) |
| `LIVE_PORT_CONGESTION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `gaports.com`, `pancanal.com`, `unctad.org`, `volumes.portoflosangeles.org` (+7 more) |
| `LIVE_SHELF_PRICE_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `commission.europa.eu`, `developers.google.com`, `schema.org`, `www.caa.go.jp` (+3 more) |
| `LLM_OUTPUT_EVALUATION_GENERAL` | `36` | `preference_pair` | 9/18 (50%) | `arxiv.org`, `gorilla.cs.berkeley.edu` |
| `LOAN_INTEREST_RATE_QUOTE_GENERAL` | `8` | `preference_pair` | 8/8 (100%) | `fiscaldata.treasury.gov` |
| `MACRO_ECONOMIC_INDICATOR_GENERAL` | `8` | `preference_pair` | 0/8 (0%) | `data.worldbank.org` |
| `MEDIA_AUTHENTICITY_CHECK_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `c2pa.org`, `dataspace.copernicus.eu`, `firstdraftnews.org`, `fotoforensics.com` (+5 more) |
| `MEDIA_FORENSIC_VERIFY_GENERAL` | `10` | `preference_pair` | 9/10 (90%) | `c2pa.org`, `csrc.nist.gov`, `exiftool.org`, `www.nist.gov` |
| `MINING_HASHPRICE_VERIFY_GENERAL` | `16` | `preference_pair` | 16/16 (100%) | `mempool.space` |
| `NEWS_HEADLINES_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `asia.nikkei.com`, `blog.gdeltproject.org`, `hn.algolia.com`, `news.ycombinator.com` (+8 more) |
| `NEWS_SEARCH_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `ONCHAIN_METRIC_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `developer.bitcoin.org`, `docs.ens.domains`, `docs.polygon.technology`, `eips.ethereum.org` (+5 more) |
| `ONCHAIN_TX_LOOKUP_GENERAL` | `36` | `preference_pair` | 9/18 (50%) | `developer.bitcoin.org`, `docs.base.org`, `docs.safe.global`, `eips.ethereum.org` (+5 more) |
| `OPTIMAL_EXECUTION_ROUTE_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `developers.circle.com`, `docs.1inch.io`, `docs.cow.fi`, `docs.curve.fi` (+10 more) |
| `PACKAGE_STATUS_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `faq.usps.com`, `www.cbp.gov`, `www.dhl.com`, `www.dhl.de` (+5 more) |
| `PAYMENT_METHOD_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `docs.stripe.com`, `www.emvco.com`, `www.europeanpaymentscouncil.eu`, `www.frbservices.org` (+4 more) |
| `PLAGIARISM_DETECTION_GENERAL` | `12` | `preference_pair` | 11/12 (92%) | `publicationethics.org`, `theory.stanford.edu`, `www.ieee.org` |
| `PRODUCT_AUTHENTICITY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `checkcoverage.apple.com`, `emvo-medicines.eu`, `fight-flash-fraud.readthedocs.io`, `organic.ams.usda.gov` (+12 more) |
| `PURCHASE_ORDER_VERIFY_GENERAL` | `36` | `preference_pair` | 9/18 (50%) | `iccwbo.org`, `www.cips.org`, `www.coso.org`, `www.ic3.gov` (+2 more) |
| `REGRESSION_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `docs.openzeppelin.com`, `docs.pytest.org`, `git-scm.com`, `google.github.io` (+8 more) |
| `REGULATORY_FILING_MONITOR_GENERAL` | `14` | `preference_pair` | 14/14 (100%) | `www.sec.gov` |
| `RESEARCH_QUERY_GENERAL` | `12` | `preference_pair` | 12/12 (100%) | `clinicaltrials.gov` |
| `RESEARCH_SYNTHESIS_GENERAL` | `36` | `preference_pair` | 9/18 (50%) | `arxiv.org`, `training.cochrane.org`, `unctad.org`, `webassembly.org` (+7 more) |
| `RETURN_POLICY_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `docs.stripe.com`, `europa.eu`, `www.consumerreports.org`, `www.ftc.gov` (+2 more) |
| `ROUTE_ETA_GENERAL` | `25` | `preference_pair` | 25/25 (100%) | `router.project-osrm.org` |
| `SANCTIONS_SCREENING_MATCH_GENERAL` | `32` | `preference_pair` | 14/14 (100%) | `home.treasury.gov`, `ofac.treasury.gov`, `sanctionssearch.ofac.treas.gov`, `www.gov.uk` |
| `SATELLITE_IMAGERY_ANALYSIS_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `SECURITY_REVIEW_GENERAL` | `18` | `preference_pair` | 18/18 (100%) | `cheatsheetseries.owasp.org`, `datatracker.ietf.org`, `docs.openzeppelin.com`, `docs.python.org` (+5 more) |
| `SENSOR_TELEMETRY_VERIFY_GENERAL` | `20` | `preference_pair` | 20/20 (100%) | `earthquake.usgs.gov` |
| `SENTIMENT_ANALYSIS_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `aclanthology.org`, `arxiv.org` |
| `SHIPMENT_DELAY_RISK_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `unctad.org`, `vat-one-stop-shop.ec.europa.eu`, `www.bis.gov`, `www.cbp.gov` (+9 more) |
| `SHIP_RATE_ETA_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `iccwbo.org`, `unctad.org`, `www.dhl.com`, `www.fedex.com` (+6 more) |
| `SKU_IN_STOCK_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `schema.org`, `www.gs1.org`, `www.rfc-editor.org` |
| `SLA_COMPLIANCE_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `csrc.nist.gov`, `sre.google`, `www.atlassian.com`, `www.rfc-editor.org` |
| `SOCIAL_BOT_DETECTION_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `SPEECH_TO_TEXT_GENERAL` | `10` | `preference_pair` | 10/10 (100%) | `arxiv.org`, `cdn.openai.com`, `github.com`, `huggingface.co` (+3 more) |
| `SPORTS_SCORE_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `STORM_ALERT_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `TASK_COMPLETION_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `TASK_EXECUTION_QUALITY_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `TELEGRAPH_KNOWLEDGE_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `TEXT_AUTHENTICITY_CHECK_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `TEXT_CLASSIFICATION_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `TEXT_GENERATION_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `TEXT_TO_SPEECH_GENERAL` | `10` | `preference_pair` | 10/10 (100%) | `arxiv.org`, `www.itu.int`, `www.speech.cs.cmu.edu`, `www.w3.org` |
| `TOKEN_HOLDER_COUNT_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `TOKEN_TOTAL_SUPPLY_VERIFY_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `TRANSACTION_RISK_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `TRAVEL_DISRUPTION_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `TRAVEL_TRANSIT_LOCK_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `TVL_LOOKUP_GENERAL` | `12` | `preference_pair` | 12/12 (100%) | `defillama.com` |
| `TWITTER_SEARCH_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `URL_SAFE_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `VALIDATOR_PERFORMANCE_VERIFY_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `VENDOR_VERIFY_GENERAL` | `30` | `preference_pair` | 12/12 (100%) | `content.naic.org`, `ec.europa.eu`, `find-and-update.company-information.service.gov.uk`, `gdpr-info.eu` (+8 more) |
| `VESSEL_TELEMETRY_VERIFY_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `VIDEO_VERIFICATION_GENERAL` | `12` | `preference_pair` | 11/12 (92%) | `c2pa.org`, `developer.chrome.com`, `ffmpeg.org`, `www.bellingcat.com` (+2 more) |
| `VULNERABILITY_TRIAGE_GENERAL` | `9` | `preference_pair` | 9/9 (100%) | `github.com` |
| `WALLET_BALANCE_CHECK_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `WAREHOUSE_INVENTORY_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `WASH_TRADING_DETECTION_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `WEATHER_CHECK_TEMPERATURE` | `1` | `truth_source` | truth_source | `public-standards / devnode-attested` |
| `WEATHER_FORECAST_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `WEATHER_FORECAST_VERIFY_GENERAL` | `34` | `preference_pair` | 3/16 (19%) | `archive-api.open-meteo.com` |
| `WEB_SEARCH_GENERAL` | `18` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
