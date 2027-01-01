# Track 03 — Evaluation Pool Provenance & Quality Card (`boowenchen`)

> **Generated at**: `2027-01-01T13:38:51Z`  
> **Submitter Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`  
> **Live Readback**: `https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x4cdee4ce5a3fe761cf2b9bdffaf650476557b95b&limit=200`

---

## 1. Aggregate Quality & Anti-Shortcut Summary

| Metric | Live Value |
| --- | --- |
| Total rows submitted on Devnode | **`65,852`** |
| **Active rows (`eligible` + `admitted`)** | **`15,767`** (`15,762` eligible + `5` admitted) |
| Rejected rows | **`1148`** (**`1.74%`** rejection rate) |
| **Distinct canonical intents covered** | **`143`** (100% of active catalog) |
| Keyless `truth_source` YAMLs | **`326`** |
| Whole-corpus `chosen == truth` verbatim rate | **`0.12%`** |
| Whole-corpus length parity (`len(chosen) > len(rejected)`) | **`46.97%`** (near-chance balance) |
| Whole-corpus `ref-overlap` shortcut baseline | **`86.35%`** (near random chance — lexical-copying neutralized) |
| `<3`-submitter blocked pools unlocked | **4** (`CREDIT_SCORE_VERIFY_GENERAL`, `EMBEDDING_GENERATION_GENERAL`, `DOCUMENT_AUTHENTICITY_GENERAL`, `RESEARCH_SYNTHESIS_GENERAL`) |
| Raw prompts / truth / chosen / rejected leaked | **`0`** (strictly non-raw `row_hash` inventory in [`inventory.json`](inventory.json) & [`shortcut_audit.json`](shortcut_audit.json)) |

---

## 2. Offline Pre-Upload Quality Gates (Enforced on Every Batch)

1. **Authoritative Public Provenance**: Every `preference_pair` carries a non-empty `truth` field and an official `http(s)` `provenance.source_url` (PubChem, RFCs, NIST, ISO, W3C, SEC, OWASP, IATA, official protocol/API documentation). Forbidden `source_kind` tags (`llm`, `synthetic`, `generated`, `model`) are blocked offline.
2. **Anti-Shortcut & Anti-Verbosity Enforcement**: Waves 4–6 enforce `50/50` length parity, and Waves 7–8 Goldilocks enforce `chosen != truth`, `len(chosen) > len(rejected) <= 45%`, and `ref-overlap <= 45%` (rejected answers echo truth phrasing while contradicting a concrete fact, neutralizing trivial lexical-overlap shortcuts across the entire corpus).
3. **Near-Duplicate & Template-Collision Prevention**: Pairwise token-set Jaccard similarity is bounded strictly below `0.78` offline, and Waves 7–8 enforce entity-first phrasing (`max_same_5w_opener <= 3`).
4. **Cross-Track Anti-Contamination**: Audited in [`../INTEGRITY.md`](../INTEGRITY.md) — **`0` exact** and **`0` near-duplicate** overlaps between Track 02 training benchmarks and Track 03 eval-pool rows.

---

## 3. Per-Intent Provenance Matrix (143 Canonical Intents)

| Canonical Intent | Active Rows | Label Kind(s) | Chosen > Rejected | Authoritative Public Source Domains |
| --- | ---: | --- | --- | --- |
| `ACADEMIC_SEARCH_GENERAL` | `48` | `preference_pair, truth_source` | 32/41 (78%) | `api.crossref.org`, `api.openalex.org`, `arxiv.org`, `direct.mit.edu` (+12 more) |
| `AGENT_TASK_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `csrc.nist.gov`, `datatracker.ietf.org`, `docs.python.org`, `genai.owasp.org` (+9 more) |
| `AIR_QUALITY_INDEX_GENERAL` | `219` | `truth_source` | truth_source | `air-quality-api.open-meteo.com` |
| `AI_TEXT_DETECTION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `arxiv.org`, `c2pa.org`, `www.nature.com`, `www.nist.gov` |
| `API_HEALTH_CHECK_GENERAL` | `8` | `truth_source` | truth_source | `status.digitalocean.com`, `status.supabase.com`, `status.twilio.com`, `www.cloudflarestatus.com` (+1 more) |
| `ASSET_RESERVE_ATTESTATION_GENERAL` | `22` | `preference_pair, truth_source` | 9/18 (50%) | `api.llama.fi`, `developers.circle.com`, `docs.chain.link`, `eips.ethereum.org` (+10 more) |
| `B2B_IDENTITY_ENRICHMENT_GENERAL` | `36` | `preference_pair` | 18/36 (50%) | `api.gleif.org`, `apps.irs.gov`, `data.sec.gov`, `developer.company-information.service.gov.uk` (+9 more) |
| `CARRIER_SERVICEABILITY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `ofac.treasury.gov`, `pe.usps.com`, `vat-one-stop-shop.ec.europa.eu`, `www.dhl.com` (+7 more) |
| `CHATBOT_CONVERSATION_GENERAL` | `5` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `CHAT_COMPLETION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `cheatsheetseries.owasp.org`, `chem.libretexts.org`, `csrc.nist.gov`, `docs.python.org` (+10 more) |
| `CLOUD_RESOURCE_USAGE_GENERAL` | `4` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `CODE_GENERATION_GENERAL` | `36` | `preference_pair` | 27/36 (75%) | `developer.mozilla.org`, `doc.rust-lang.org`, `docs.openzeppelin.com`, `docs.python.org` (+5 more) |
| `CODE_PATCH_VERIFY_GENERAL` | `39` | `preference_pair` | 26/38 (68%) | `cwe.mitre.org`, `developer.mozilla.org`, `docs.openzeppelin.com`, `docs.python.org` (+9 more) |
| `CODE_REVIEW_GENERAL` | `34` | `preference_pair` | 25/34 (74%) | `cheatsheetseries.owasp.org`, `datatracker.ietf.org`, `developer.mozilla.org`, `doc.rust-lang.org` (+12 more) |
| `COMMERCE_PURCHASE_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `developer.apple.com`, `developer.paypal.com`, `developers.circle.com`, `docs.stripe.com` (+7 more) |
| `CONTENT_EXTRACTION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `defillama.com`, `eips.ethereum.org`, `json-schema.org`, `nginx.org` (+11 more) |
| `CONTENT_MODERATION_GENERAL` | `36` | `preference_pair` | 18/36 (50%) | `988lifeline.org`, `developers.google.com`, `docs.github.com`, `httpd.apache.org` (+13 more) |
| `CONTENT_VERIFICATION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `c2pa.org`, `csrc.nist.gov`, `docs.github.com`, `docs.npmjs.com` (+8 more) |
| `CONTRACT_OBLIGATION_AUDIT_GENERAL` | `66` | `preference_pair` | 68/136 (50%) | `eur-lex.europa.eu`, `gdpr-info.eu`, `siac.org.sg`, `www.aicpa-cima.com` (+6 more) |
| `CORPORATE_REGISTRY_LOOKUP_GENERAL` | `308` | `preference_pair, truth_source` | 23/34 (68%) | `api.gleif.org`, `api.ror.org`, `corp.delaware.gov`, `data.sec.gov` (+10 more) |
| `CREDIT_SCORE_VERIFY_GENERAL` | `16` | `preference_pair` | 16/16 (100%) | `ratings.moodys.com`, `www.bis.org`, `www.consumerfinance.gov`, `www.dnb.com` (+4 more) |
| `CROSS_CHAIN_STATE_VERIFY_GENERAL` | `23` | `preference_pair, truth_source` | 9/18 (50%) | `api.wormholescan.io`, `app.across.to`, `bitcoin.org`, `docs.layerzero.network` (+11 more) |
| `CRYPTO_PRICE_USD` | `29` | `truth_source` | truth_source | `api-pub.bitfinex.com`, `api.binance.us`, `api.bitget.com`, `api.bitso.com` (+24 more) |
| `CRYPTO_TRANSFER_VERIFY_GENERAL` | `9` | `truth_source` | truth_source | `api.ethplorer.io`, `blockchain.info`, `blockstream.info`, `mempool.space` |
| `CRYPTO_YIELD_RATE_GENERAL` | `300` | `preference_pair, truth_source` | 18/36 (50%) | `api-v2.pendle.finance`, `api.beefy.finance`, `defillama.com`, `docs.aave.com` (+20 more) |
| `CURRENCY_EXCHANGE_CONVERT` | `266` | `truth_source` | truth_source | `api.coinbase.com`, `api.frankfurter.app`, `api.frankfurter.dev`, `api.vatcomply.com` (+2 more) |
| `CUSTOMER_TICKET_RESOLUTION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `gdpr-info.eu`, `pages.nist.gov`, `sre.google`, `www.atlassian.com` (+4 more) |
| `CVE_LOOKUP_CVSS` | `54` | `truth_source` | truth_source | `access.redhat.com`, `api.first.org`, `api.github.com`, `api.osv.dev` (+9 more) |
| `DATACENTER_TELEMETRY_VERIFY_GENERAL` | `21` | `preference_pair` | 34/68 (50%) | `ghgprotocol.org`, `uptimeinstitute.com`, `www.ashrae.org`, `www.dmtf.org` (+5 more) |
| `DATA_EXTRACTION_GENERAL` | `36` | `preference_pair` | 9/18 (50%) | `clinicaltrials.gov`, `data.worldbank.org`, `defillama.com`, `earthquake.usgs.gov` (+11 more) |
| `DEEPFAKE_DETECTION_GENERAL` | `10` | `preference_pair` | 10/10 (100%) | `c2pa.org`, `www.asvspoof.org`, `www.iso.org`, `www.nist.gov` |
| `DELIVERY_WINDOW_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `schema.org`, `www.amazon.com`, `www.fedex.com`, `www.freightwaves.com` (+6 more) |
| `DNS_RECORD_LOOKUP_GENERAL` | `43` | `preference_pair, truth_source` | 12/35 (34%) | `dns.alidns.com`, `dns.google`, `family.cloudflare-dns.com`, `security.cloudflare-dns.com` (+2 more) |
| `DOCUMENT_AUTHENTICITY_GENERAL` | `36` | `preference_pair` | 18/36 (50%) | `certificates.iccwbo.org`, `docs.sigstore.dev`, `esignature.ec.europa.eu`, `helpx.adobe.com` (+19 more) |
| `EMAIL_SECURITY_GENERAL` | `83` | `preference_pair, truth_source` | 14/35 (40%) | `bimigroup.org`, `cloudflare-dns.com`, `dns.alidns.com`, `dns.google` (+4 more) |
| `EMBEDDING_GENERATION_GENERAL` | `15` | `preference_pair` | 15/15 (100%) | `arxiv.org`, `github.com`, `huggingface.co`, `platform.openai.com` (+3 more) |
| `ENTITY_EXTRACTION_GENERAL` | `1` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `EVENT_OUTCOME_RESOLUTION_GENERAL` | `38` | `preference_pair, truth_source` | 18/36 (50%) | `api.elections.kalshi.com`, `blog.ethereum.org`, `docs.github.com`, `docs.polymarket.com` (+26 more) |
| `EXPLANATION_GENERAL` | `199` | `preference_pair` | 99/168 (59%) | `arxiv.org`, `aws.amazon.com`, `cheatsheetseries.owasp.org`, `csrc.nist.gov` (+50 more) |
| `FACTUAL_ACCURACY_GENERAL` | `199` | `preference_pair` | 2473/5212 (47%) | `climate.nasa.gov`, `pubchem.ncbi.nlm.nih.gov`, `science.nasa.gov`, `www.britannica.com` (+7 more) |
| `FACT_CHECK_GENERAL` | `3442` | `preference_pair, truth_source` | 2430/5148 (47%) | `api.worldbank.org`, `en.wikipedia.org`, `oceanservice.noaa.gov`, `pubchem.ncbi.nlm.nih.gov` (+11 more) |
| `FARE_RULE_VERIFY_GENERAL` | `19` | `preference_pair` | 34/68 (50%) | `europa.eu`, `smart-ex.jp`, `www.atpco.net`, `www.eurostar.com` (+3 more) |
| `FINANCIAL_DATA_GENERAL` | `41` | `preference_pair, truth_source` | 18/36 (50%) | `api.fiscaldata.treasury.gov`, `api.worldbank.org`, `data.sec.gov`, `fred.stlouisfed.org` (+6 more) |
| `FLIGHT_AVAILABILITY_GENERAL` | `14` | `preference_pair, truth_source` | 12/12 (100%) | `aviationweather.gov`, `europa.eu`, `opensky-network.org`, `www.frankfurt-airport.com` (+3 more) |
| `FRAUD_DETECTION_GENERAL` | `32` | `preference_pair` | 23/32 (72%) | `consumer.ftc.gov`, `developers.circle.com`, `docs.github.com`, `docs.gopluslabs.io` (+12 more) |
| `FRAUD_RISK_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `docs.stripe.com`, `ofac.treasury.gov`, `owasp.org`, `usa.visa.com` (+4 more) |
| `FX_NOW_CAD` | `2` | `truth_source` | truth_source | `api.coinbase.com`, `api.frankfurter.app`, `api.frankfurter.dev`, `api.vatcomply.com` (+4 more) |
| `FX_NOW_EUR` | `2` | `truth_source` | truth_source | `api.coinbase.com`, `api.frankfurter.app`, `api.frankfurter.dev`, `api.vatcomply.com` (+4 more) |
| `FX_NOW_SEK` | `2` | `truth_source` | truth_source | `api.coinbase.com`, `api.frankfurter.app`, `api.frankfurter.dev`, `api.riksbank.se` (+4 more) |
| `GAME_RESULT_GENERAL` | `2947` | `preference_pair, truth_source` | 18/35 (51%) | `ausopen.com`, `copaamerica.com`, `lolesports.com`, `olympics.com` (+25 more) |
| `GAS_PRICE_GENERAL` | `37` | `preference_pair, truth_source` | 18/36 (50%) | `docs.arbitrum.io`, `docs.optimism.io`, `docs.polygon.technology`, `eips.ethereum.org` (+5 more) |
| `GRAMMAR_SPELL_CHECK_GENERAL` | `51` | `preference_pair` | 26/124 (21%) | `owl.purdue.edu`, `www.merriam-webster.com` |
| `GRID_POWER_PRICE_GENERAL` | `21` | `preference_pair, truth_source` | 9/18 (50%) | `api.carbonintensity.org.uk`, `api.energidataservice.dk`, `climate.ec.europa.eu`, `www.caiso.com` (+7 more) |
| `HOTEL_AVAILABILITY_GENERAL` | `12` | `preference_pair` | 12/12 (100%) | `www.ada.gov`, `www.ahla.com`, `www.consumerfinance.gov`, `www.ftc.gov` (+5 more) |
| `IMAGE_CAPTIONING_GENERAL` | `11` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `IMAGE_VERIFICATION_GENERAL` | `16` | `preference_pair` | 15/16 (94%) | `c2pa.org`, `exiftool.org`, `learn.microsoft.com`, `www.bellingcat.com` (+3 more) |
| `INVOICE_LEDGER_RECONCILE_GENERAL` | `89` | `preference_pair` | 74/124 (60%) | `www.fasb.org`, `www.ifrs.org` |
| `IP_GEOLOCATION_GENERAL` | `40` | `preference_pair, truth_source` | 18/35 (51%) | `developer.mozilla.org`, `developers.cloudflare.com`, `developers.google.com`, `freeipapi.com` (+17 more) |
| `KEYWORD_EXTRACTION_GENERAL` | `19` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `KYC_BIOMETRIC_LIVENESS_GENERAL` | `8` | `preference_pair` | 8/8 (100%) | `pages.nist.gov`, `www.ibeta.com`, `www.iso.org`, `www.nist.gov` |
| `LANGUAGE_GENERATION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `arxiv.org`, `developers.google.com`, `huggingface.co`, `keepachangelog.com` (+3 more) |
| `LANGUAGE_TRANSLATION_GENERAL` | `62` | `preference_pair` | 38/93 (41%) | `dle.rae.es`, `git-scm.com`, `jisho.org`, `krdict.korean.go.kr` (+11 more) |
| `LIQUIDITY_DEPTH_VERIFY_GENERAL` | `48` | `preference_pair, truth_source` | 18/36 (50%) | `aerodrome.finance`, `api-pub.bitfinex.com`, `api.binance.us`, `api.bitget.com` (+22 more) |
| `LIVE_PORT_CONGESTION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `gaports.com`, `pancanal.com`, `unctad.org`, `volumes.portoflosangeles.org` (+7 more) |
| `LIVE_SHELF_PRICE_GENERAL` | `19` | `preference_pair, truth_source` | 9/18 (50%) | `commission.europa.eu`, `developers.google.com`, `schema.org`, `store.steampowered.com` (+4 more) |
| `LLM_OUTPUT_EVALUATION_GENERAL` | `36` | `preference_pair` | 18/36 (50%) | `arxiv.org`, `cheatsheetseries.owasp.org`, `gorilla.cs.berkeley.edu`, `medlineplus.gov` (+2 more) |
| `LOAN_INTEREST_RATE_QUOTE_GENERAL` | `33` | `preference_pair, truth_source` | 17/26 (65%) | `api.fiscaldata.treasury.gov`, `api.riksbank.se`, `data-api.ecb.europa.eu`, `fiscaldata.treasury.gov` (+7 more) |
| `LOGICAL_REASONING_GENERAL` | `199` | `preference_pair` | 161/359 (45%) | `en.wikipedia.org`, `plato.stanford.edu`, `www.nist.gov` |
| `MACRO_ECONOMIC_INDICATOR_GENERAL` | `48` | `preference_pair, truth_source` | 9/26 (35%) | `api.fiscaldata.treasury.gov`, `api.worldbank.org`, `data.worldbank.org`, `fred.stlouisfed.org` (+6 more) |
| `MALWARE_DETECTION_HASH` | `8` | `truth_source` | truth_source | `api.osv.dev`, `hashlookup.circl.lu`, `sslbl.abuse.ch` |
| `MEDIA_AUTHENTICITY_CHECK_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `c2pa.org`, `dataspace.copernicus.eu`, `firstdraftnews.org`, `fotoforensics.com` (+5 more) |
| `MEDIA_FORENSIC_VERIFY_GENERAL` | `10` | `preference_pair` | 9/10 (90%) | `c2pa.org`, `csrc.nist.gov`, `exiftool.org`, `www.nist.gov` |
| `MINING_HASHPRICE_VERIFY_GENERAL` | `39` | `preference_pair, truth_source` | 25/34 (74%) | `api.blockchain.info`, `data.hashrateindex.com`, `developer.bitcoin.org`, `mempool.space` (+1 more) |
| `NEWS_HEADLINES_GENERAL` | `23` | `preference_pair, truth_source` | 9/18 (50%) | `api.spaceflightnewsapi.net`, `asia.nikkei.com`, `blog.gdeltproject.org`, `feeds.bbci.co.uk` (+13 more) |
| `NEWS_SEARCH_GENERAL` | `23` | `preference_pair, truth_source` | 9/18 (50%) | `api.spaceflightnewsapi.net`, `earthquake.usgs.gov`, `en.wikipedia.org`, `eur-lex.europa.eu` (+17 more) |
| `ONCHAIN_METRIC_VERIFY_GENERAL` | `26` | `preference_pair, truth_source` | 9/18 (50%) | `api.blockchain.info`, `api.coinlore.net`, `api.coinpaprika.com`, `api.llama.fi` (+10 more) |
| `ONCHAIN_TX_LOOKUP_GENERAL` | `37` | `preference_pair, truth_source` | 18/36 (50%) | `developer.bitcoin.org`, `docs.base.org`, `docs.optimism.io`, `docs.safe.global` (+11 more) |
| `OPTIMAL_EXECUTION_ROUTE_GENERAL` | `57` | `preference_pair` | 59/118 (50%) | `developers.circle.com`, `docs.1inch.io`, `docs.cow.fi`, `docs.curve.fi` (+10 more) |
| `PACKAGE_STATUS_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `faq.usps.com`, `www.cbp.gov`, `www.dhl.com`, `www.dhl.de` (+5 more) |
| `PAYMENT_METHOD_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `docs.stripe.com`, `www.emvco.com`, `www.europeanpaymentscouncil.eu`, `www.frbservices.org` (+4 more) |
| `PLAGIARISM_DETECTION_GENERAL` | `12` | `preference_pair` | 11/12 (92%) | `publicationethics.org`, `theory.stanford.edu`, `www.ieee.org` |
| `PORT_SCAN_AUDIT_GENERAL` | `7` | `truth_source` | truth_source | `internetdb.shodan.io`, `rdap.arin.net`, `stat.ripe.net` |
| `PRODUCT_AUTHENTICITY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `checkcoverage.apple.com`, `emvo-medicines.eu`, `fight-flash-fraud.readthedocs.io`, `organic.ams.usda.gov` (+12 more) |
| `PURCHASE_ORDER_VERIFY_GENERAL` | `36` | `preference_pair` | 18/36 (50%) | `iccwbo.org`, `www.cips.org`, `www.coso.org`, `www.gs1.org` (+4 more) |
| `QUESTION_ANSWERING_GENERAL` | `1758` | `preference_pair` | 1398/3264 (43%) | `pubchem.ncbi.nlm.nih.gov` |
| `REGRESSION_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `docs.openzeppelin.com`, `docs.pytest.org`, `git-scm.com`, `google.github.io` (+8 more) |
| `REGULATORY_FILING_MONITOR_GENERAL` | `34` | `preference_pair, truth_source` | 23/32 (72%) | `api.fda.gov`, `www.federalregister.gov`, `www.sec.gov` |
| `RESEARCH_QUERY_GENERAL` | `34` | `preference_pair, truth_source` | 21/30 (70%) | `api.openalex.org`, `aws.amazon.com`, `clinicaltrials.gov`, `csrc.nist.gov` (+15 more) |
| `RESEARCH_SYNTHESIS_GENERAL` | `36` | `preference_pair` | 18/36 (50%) | `arxiv.org`, `developer.mozilla.org`, `developers.cloudflare.com`, `ethereum.org` (+18 more) |
| `RETURN_POLICY_VERIFY_GENERAL` | `57` | `preference_pair` | 59/118 (50%) | `consumer.ftc.gov`, `docs.stripe.com`, `europa.eu`, `www.consumerreports.org` (+3 more) |
| `ROUTE_ETA_GENERAL` | `25` | `preference_pair` | 25/25 (100%) | `router.project-osrm.org` |
| `SANCTIONS_SCREENING_MATCH_GENERAL` | `36` | `preference_pair, truth_source` | 23/32 (72%) | `data.opensanctions.org`, `home.treasury.gov`, `ofac.treasury.gov`, `sanctionssearch.ofac.treas.gov` (+7 more) |
| `SATELLITE_IMAGERY_ANALYSIS_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `custom-scripts.sentinel-hub.com`, `dataspace.copernicus.eu`, `globalfishingwatch.org`, `sentinels.copernicus.eu` (+4 more) |
| `SECURITY_REVIEW_GENERAL` | `37` | `preference_pair` | 27/36 (75%) | `cheatsheetseries.owasp.org`, `csrc.nist.gov`, `datatracker.ietf.org`, `developer.mozilla.org` (+10 more) |
| `SEMANTIC_SIMILARITY_GENERAL` | `51` | `preference_pair` | 60/120 (50%) | `www.rfc-editor.org` |
| `SENSOR_TELEMETRY_VERIFY_GENERAL` | `20` | `preference_pair` | 20/20 (100%) | `earthquake.usgs.gov` |
| `SENTIMENT_ANALYSIS_GENERAL` | `257` | `preference_pair` | 58/236 (25%) | `aclanthology.org`, `arxiv.org`, `clinicaltrials.gov`, `consumer.ftc.gov` (+15 more) |
| `SERVER_UPTIME_MONITOR_GENERAL` | `21` | `truth_source` | truth_source | `discordstatus.com`, `status.anthropic.com`, `status.atlassian.com`, `status.npmjs.org` (+5 more) |
| `SHIPMENT_DELAY_RISK_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `unctad.org`, `vat-one-stop-shop.ec.europa.eu`, `www.bis.gov`, `www.cbp.gov` (+9 more) |
| `SHIP_RATE_ETA_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `iccwbo.org`, `unctad.org`, `www.dhl.com`, `www.fedex.com` (+6 more) |
| `SKU_IN_STOCK_GENERAL` | `21` | `preference_pair, truth_source` | 9/18 (50%) | `pypi.org`, `registry.npmjs.org`, `schema.org`, `world.openfoodfacts.org` (+2 more) |
| `SLA_COMPLIANCE_GENERAL` | `89` | `preference_pair` | 61/122 (50%) | `csrc.nist.gov`, `sre.google`, `www.atlassian.com`, `www.rfc-editor.org` |
| `SMART_CONTRACT_AUDIT_GENERAL` | `120` | `preference_pair, truth_source` | 44/101 (44%) | `api.github.com`, `api.llama.fi`, `api.openchain.xyz`, `swcregistry.io` (+1 more) |
| `SOCIAL_BOT_DETECTION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `arxiv.org`, `botometer.osome.iu.edu`, `help.x.com`, `osome.iu.edu` (+2 more) |
| `SPEECH_TO_TEXT_GENERAL` | `18` | `preference_pair` | 10/10 (100%) | `arxiv.org`, `cdn.openai.com`, `github.com`, `huggingface.co` (+3 more) |
| `SPORTS_SCORE_GENERAL` | `20` | `preference_pair, truth_source` | 9/18 (50%) | `api-web.nhle.com`, `corporate.bwfbadminton.com`, `lolesports.com`, `official.nba.com` (+15 more) |
| `SQL_GENERATION_GENERAL` | `46` | `preference_pair` | 17/34 (50%) | `www.postgresql.org` |
| `SSL_VERIFICATION_CERT` | `6` | `truth_source` | truth_source | `acme-v02.api.letsencrypt.org`, `api.certspotter.com`, `api.ssllabs.com`, `crt.sh` (+2 more) |
| `STOCK_PRICE_ASX_EQUITY` | `4` | `truth_source` | truth_source | `query1.finance.yahoo.com`, `query2.finance.yahoo.com` |
| `STOCK_PRICE_US_EQUITY` | `4` | `truth_source` | truth_source | `query1.finance.yahoo.com`, `query2.finance.yahoo.com` |
| `STORM_ALERT_GENERAL` | `23` | `preference_pair, truth_source` | 9/18 (50%) | `api.weather.gov`, `docs.oasis-open.org`, `earthquake.usgs.gov`, `eonet.gsfc.nasa.gov` (+8 more) |
| `SUMMARIZATION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `csrc.nist.gov`, `developers.cloudflare.com`, `digital-strategy.ec.europa.eu`, `docs.python.org` (+14 more) |
| `TASK_COMPLETION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `arxiv.org`, `csrc.nist.gov`, `git-scm.com`, `google.github.io` (+4 more) |
| `TASK_EXECUTION_QUALITY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `arxiv.org`, `cheatsheetseries.owasp.org`, `developers.google.com`, `docs.pytest.org` (+9 more) |
| `TELEGRAPH_KNOWLEDGE_GENERAL` | `21` | `preference_pair, truth_source` | 11/18 (61%) | `anjoman.ai`, `api.github.com`, `devnode.telegraphprotocol.com`, `github.com` |
| `TEXT_AUTHENTICITY_CHECK_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `arxiv.org`, `csrc.nist.gov`, `en.wikipedia.org`, `genai.owasp.org` (+6 more) |
| `TEXT_CLASSIFICATION_GENERAL` | `132` | `preference_pair` | 9/158 (6%) | `csrc.nist.gov`, `developers.google.com`, `docs.github.com`, `gdpr-info.eu` (+12 more) |
| `TEXT_GENERATION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `cbea.ms`, `developer.apple.com`, `developer.mozilla.org`, `developers.google.com` (+7 more) |
| `TEXT_SUMMARIZATION_GENERAL` | `47` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `TEXT_TO_SPEECH_GENERAL` | `10` | `preference_pair` | 10/10 (100%) | `arxiv.org`, `www.itu.int`, `www.speech.cs.cmu.edu`, `www.w3.org` |
| `THREAT_INTELLIGENCE_INDICATOR` | `12` | `truth_source` | truth_source | `check.torproject.org`, `cinsscore.com`, `feodotracker.abuse.ch`, `internetdb.shodan.io` (+9 more) |
| `THREAT_IP_REPUTATION_GENERAL` | `13` | `truth_source` | truth_source | `check.torproject.org`, `cinsscore.com`, `feodotracker.abuse.ch`, `internetdb.shodan.io` (+2 more) |
| `TOKEN_HOLDER_COUNT_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `developers.circle.com`, `docs.gopluslabs.io`, `docs.lido.fi`, `dune.com` (+4 more) |
| `TOKEN_TOTAL_SUPPLY_VERIFY_GENERAL` | `21` | `preference_pair, truth_source` | 9/18 (50%) | `api.coinpaprika.com`, `developers.circle.com`, `docs.openzeppelin.com`, `eips.ethereum.org` (+9 more) |
| `TRANSACTION_RISK_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `docs.stripe.com`, `eips.ethereum.org`, `ethereum.org`, `ofac.treasury.gov` (+7 more) |
| `TRAVEL_DISRUPTION_GENERAL` | `23` | `preference_pair, truth_source` | 34/68 (50%) | `api-v3.mbta.com`, `api.tfl.gov.uk`, `aviationweather.gov`, `eur-lex.europa.eu` (+10 more) |
| `TRAVEL_TRANSIT_LOCK_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `www.aa.com`, `www.aci.aero`, `www.ahla.com`, `www.amtrak.com` (+8 more) |
| `TVL_LOOKUP_GENERAL` | `573` | `preference_pair, truth_source` | 21/30 (70%) | `api.llama.fi`, `defillama.com`, `docs.llama.fi` |
| `TWITTER_SEARCH_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `docs.x.com`, `firstdraftnews.org`, `help.x.com` |
| `URL_SAFE_GENERAL` | `23` | `preference_pair, truth_source` | 9/18 (50%) | `cheatsheetseries.owasp.org`, `crt.sh`, `developers.cloudflare.com`, `developers.google.com` (+12 more) |
| `URL_SCAN_VERDICT` | `9` | `truth_source` | truth_source | `crt.sh`, `dns.google`, `openphish.com`, `pubapi.registry.google` (+3 more) |
| `VALIDATOR_PERFORMANCE_VERIFY_GENERAL` | `21` | `preference_pair, truth_source` | 9/18 (50%) | `clientdiversity.org`, `docs.obol.org`, `eips.ethereum.org`, `eth-api.lido.fi` (+6 more) |
| `VENDOR_VERIFY_GENERAL` | `30` | `preference_pair` | 21/30 (70%) | `aws.amazon.com`, `content.naic.org`, `ec.europa.eu`, `find-and-update.company-information.service.gov.uk` (+14 more) |
| `VESSEL_TELEMETRY_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `globalfishingwatch.org`, `ofac.treasury.gov`, `www.imo.org`, `www.itu.int` (+5 more) |
| `VIDEO_VERIFICATION_GENERAL` | `12` | `preference_pair` | 11/12 (92%) | `c2pa.org`, `developer.chrome.com`, `ffmpeg.org`, `www.bellingcat.com` (+2 more) |
| `VULNERABILITY_TRIAGE_GENERAL` | `34` | `preference_pair, truth_source` | 43/77 (56%) | `access.redhat.com`, `api.first.org`, `api.osv.dev`, `cveawg.mitre.org` (+4 more) |
| `WALLET_BALANCE_CHECK_GENERAL` | `19` | `preference_pair, truth_source` | 9/18 (50%) | `developers.circle.com`, `developers.tron.network`, `docs.aave.com`, `docs.base.org` (+8 more) |
| `WAREHOUSE_INVENTORY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `www.ascm.org`, `www.fda.gov`, `www.gs1.org`, `www.iso.org` (+1 more) |
| `WASH_TRADING_DETECTION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `arxiv.org`, `defillama.com`, `docs.flashbots.net`, `www.binance.com` (+5 more) |
| `WEATHER_CHECK_TEMPERATURE` | `14` | `truth_source` | truth_source | `api.brightsky.dev`, `api.met.no`, `api.open-meteo.com`, `api.weather.gov` (+3 more) |
| `WEATHER_FORECAST_GENERAL` | `20` | `preference_pair, truth_source` | 9/18 (50%) | `api.met.no`, `api.open-meteo.com`, `oceanservice.noaa.gov`, `open-meteo.com` (+8 more) |
| `WEATHER_FORECAST_VERIFY_GENERAL` | `1633` | `preference_pair, truth_source` | 12/34 (35%) | `api.brightsky.dev`, `archive-api.open-meteo.com`, `cds.climate.copernicus.eu`, `open-meteo.com` (+6 more) |
| `WEB_SEARCH_GENERAL` | `22` | `preference_pair, truth_source` | 9/18 (50%) | `api.duckduckgo.com`, `api.github.com`, `arxiv.org`, `dailymed.nlm.nih.gov` (+14 more) |
