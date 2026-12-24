# Track 03 — Evaluation Pool Provenance & Quality Card (`boowenchen`)

- **Updated**: `2026-12-24 UTC`
- **Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **Live Readback**: `https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x4cdee4ce5a3fe761cf2b9bdffaf650476557b95b&limit=500`
- **Coverage & Curated Summary**: [`CURATED-CLAIM.md`](CURATED-CLAIM.md) · [`curated_claim.json`](curated_claim.json)

---

## 1. Aggregate Summary (`2026-12-24 UTC`)

| Metric | Live Value |
| --- | --- |
| **Live active rows on Devnode** | **`4,660`** (`4,658 eligible + 2 admitted`) across **`142/142` canonical intents (100%)** |
| **Curated primary set (Waves 4–11)** | **`4,158`** active rows (length-balanced and anti-shortcut batches; excludes 502 early Day-1 rows) |
| **Anti-shortcut core (Waves 7–11)** | **`2,059`** active rows (`0.00%` `chosen == truth`) |
| Total rows submitted | **`7,091`** (`1,992` quarantine · `429` rejected · `10` superseded) |
| Keyless `truth_source` YAMLs | **`35`** |
| Whole-corpus `chosen == truth` verbatim rate | **`0.50%`** (`0.00%` across Waves 7–10) |
| Per-wave `ref-overlap` profile (`shortcut_audit.json`) | Waves 1–6: `80.5–98.3%` factual overlap · Waves 7–8: `4.4–17.4%` anti-shortcut paraphrase · Waves 9–10: balanced parity (pooled `~45.2%`) |
| `<3`-submitter pools unlocked | **4** (`CREDIT_SCORE_VERIFY_GENERAL`, `EMBEDDING_GENERATION_GENERAL`, `DOCUMENT_AUTHENTICITY_GENERAL`, `RESEARCH_SYNTHESIS_GENERAL`) |
| Raw text published in repo | **`0`** (non-raw `row_hash` inventory only) |

---

## 2. Offline Pre-Upload Quality Gates (Enforced on Every Batch)

1. **Authoritative Public Provenance**: Every `preference_pair` carries a non-empty `truth` field and an official `http(s)` `provenance.source_url` (PubChem, RFCs, NIST, ISO, W3C, SEC, OWASP, IATA, official protocol/API documentation). Forbidden `source_kind` tags (`llm`, `synthetic`, `generated`, `model`) are blocked offline.
2. **Anti-Shortcut & Anti-Verbosity Enforcement**: Waves 4–6 enforce `50/50` length parity, and Waves 7–8 Goldilocks enforce `chosen != truth`, `len(chosen) > len(rejected) <= 45%`, and `ref-overlap <= 45%` (rejected answers echo truth phrasing while contradicting a concrete fact, neutralizing trivial lexical-overlap shortcuts across the entire corpus).
3. **Near-Duplicate & Template-Collision Prevention**: Pairwise token-set Jaccard similarity is bounded strictly below `0.78` offline, and Waves 7–8 enforce entity-first phrasing (`max_same_5w_opener <= 3`).
4. **Cross-Track Anti-Contamination**: Audited in [`../INTEGRITY.md`](../INTEGRITY.md) — **`0` exact** and **`0` near-duplicate** overlaps between Track 02 training benchmarks and Track 03 eval-pool rows.

---

## 3. Per-Intent Provenance Matrix (142 Canonical Intents — 100% Coverage)

| Canonical Intent | Active Rows | Label Kind(s) | Chosen > Rejected | Authoritative Public Source Domains |
| --- | ---: | --- | --- | --- |
| `ACADEMIC_SEARCH_GENERAL` | `42` | `preference_pair` | 32/41 (78%) | `arxiv.org`, `direct.mit.edu`, `dl.acm.org`, `doi.org` (+7 more) |
| `AGENT_TASK_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `csrc.nist.gov`, `datatracker.ietf.org`, `docs.python.org`, `genai.owasp.org` (+9 more) |
| `AIR_QUALITY_INDEX_GENERAL` | `1` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `AI_TEXT_DETECTION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `arxiv.org`, `c2pa.org`, `www.nature.com`, `www.nist.gov` |
| `API_HEALTH_CHECK_GENERAL` | `1` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `ASSET_RESERVE_ATTESTATION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `developers.circle.com`, `docs.chain.link`, `eips.ethereum.org`, `l2beat.com` (+8 more) |
| `B2B_IDENTITY_ENRICHMENT_GENERAL` | `36` | `preference_pair` | 18/36 (50%) | `api.gleif.org`, `apps.irs.gov`, `data.sec.gov`, `developer.company-information.service.gov.uk` (+9 more) |
| `CARRIER_SERVICEABILITY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `ofac.treasury.gov`, `pe.usps.com`, `vat-one-stop-shop.ec.europa.eu`, `www.dhl.com` (+7 more) |
| `CHATBOT_CONVERSATION_GENERAL` | `3` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `CHAT_COMPLETION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `cheatsheetseries.owasp.org`, `chem.libretexts.org`, `csrc.nist.gov`, `docs.python.org` (+10 more) |
| `CLOUD_RESOURCE_USAGE_GENERAL` | `4` | `preference_pair` | 2/4 (50%) | `cloud.google.com`, `docs.aws.amazon.com`, `docs.kernel.org`, `kubernetes.io` |
| `CODE_GENERATION_GENERAL` | `36` | `preference_pair` | 27/36 (75%) | `developer.mozilla.org`, `doc.rust-lang.org`, `docs.openzeppelin.com`, `docs.python.org` (+5 more) |
| `CODE_PATCH_VERIFY_GENERAL` | `38` | `preference_pair` | 26/38 (68%) | `cwe.mitre.org`, `developer.mozilla.org`, `docs.openzeppelin.com`, `docs.python.org` (+9 more) |
| `CODE_REVIEW_GENERAL` | `34` | `preference_pair` | 25/34 (74%) | `cheatsheetseries.owasp.org`, `datatracker.ietf.org`, `developer.mozilla.org`, `doc.rust-lang.org` (+12 more) |
| `COMMERCE_PURCHASE_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `developer.apple.com`, `developer.paypal.com`, `developers.circle.com`, `docs.stripe.com` (+7 more) |
| `CONTENT_EXTRACTION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `defillama.com`, `eips.ethereum.org`, `json-schema.org`, `nginx.org` (+11 more) |
| `CONTENT_MODERATION_GENERAL` | `36` | `preference_pair` | 18/36 (50%) | `988lifeline.org`, `developers.google.com`, `docs.github.com`, `httpd.apache.org` (+13 more) |
| `CONTENT_VERIFICATION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `c2pa.org`, `csrc.nist.gov`, `docs.github.com`, `docs.npmjs.com` (+8 more) |
| `CONTRACT_OBLIGATION_AUDIT_GENERAL` | `36` | `preference_pair` | 18/36 (50%) | `eur-lex.europa.eu`, `gdpr-info.eu`, `siac.org.sg`, `www.aicpa-cima.com` (+6 more) |
| `CORPORATE_REGISTRY_LOOKUP_GENERAL` | `34` | `preference_pair` | 23/34 (68%) | `api.gleif.org`, `corp.delaware.gov`, `ec.europa.eu`, `sam.gov` (+7 more) |
| `CREDIT_SCORE_VERIFY_GENERAL` | `16` | `preference_pair` | 16/16 (100%) | `ratings.moodys.com`, `www.bis.org`, `www.consumerfinance.gov`, `www.dnb.com` (+4 more) |
| `CROSS_CHAIN_STATE_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `bitcoin.org`, `docs.layerzero.network`, `docs.optimism.io`, `docs.soliditylang.org` (+8 more) |
| `CRYPTO_PRICE_USD` | `6` | `truth_source` | truth_source | `public-standards / devnode-attested` |
| `CRYPTO_TRANSFER_VERIFY_GENERAL` | `2` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `CRYPTO_YIELD_RATE_GENERAL` | `36` | `preference_pair` | 18/36 (50%) | `defillama.com`, `docs.aave.com`, `docs.compound.finance`, `docs.eigenlayer.xyz` (+16 more) |
| `CURRENCY_EXCHANGE_CONVERT` | `2` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `CUSTOMER_TICKET_RESOLUTION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `gdpr-info.eu`, `pages.nist.gov`, `sre.google`, `www.atlassian.com` (+4 more) |
| `CVE_LOOKUP_CVSS` | `4` | `truth_source` | truth_source | `public-standards / devnode-attested` |
| `DATACENTER_TELEMETRY_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `ghgprotocol.org`, `uptimeinstitute.com`, `www.ashrae.org`, `www.dmtf.org` (+5 more) |
| `DATA_EXTRACTION_GENERAL` | `26` | `preference_pair` | 9/18 (50%) | `clinicaltrials.gov`, `data.worldbank.org`, `defillama.com`, `earthquake.usgs.gov` (+11 more) |
| `DEEPFAKE_DETECTION_GENERAL` | `10` | `preference_pair` | 10/10 (100%) | `c2pa.org`, `www.asvspoof.org`, `www.iso.org`, `www.nist.gov` |
| `DELIVERY_WINDOW_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `schema.org`, `www.amazon.com`, `www.fedex.com`, `www.freightwaves.com` (+6 more) |
| `DNS_RECORD_LOOKUP_GENERAL` | `29` | `preference_pair` | 12/35 (34%) | `dns.google`, `www.iana.org`, `www.rfc-editor.org` |
| `DOCUMENT_AUTHENTICITY_GENERAL` | `36` | `preference_pair` | 18/36 (50%) | `certificates.iccwbo.org`, `docs.sigstore.dev`, `esignature.ec.europa.eu`, `helpx.adobe.com` (+19 more) |
| `EMAIL_SECURITY_GENERAL` | `31` | `preference_pair` | 14/35 (40%) | `bimigroup.org`, `dns.google`, `support.google.com`, `www.cisa.gov` (+1 more) |
| `EMBEDDING_GENERATION_GENERAL` | `15` | `preference_pair` | 15/15 (100%) | `arxiv.org`, `github.com`, `huggingface.co`, `platform.openai.com` (+3 more) |
| `ENTITY_EXTRACTION_GENERAL` | `1` | `preference_pair` | 1/2 (50%) | `www.sec.gov`, `spacy.io`, `universaldependencies.org` |
| `EVENT_OUTCOME_RESOLUTION_GENERAL` | `36` | `preference_pair` | 18/36 (50%) | `blog.ethereum.org`, `docs.github.com`, `docs.polymarket.com`, `docs.uma.xyz` (+24 more) |
| `EXPLANATION_GENERAL` | `199` | `preference_pair` | 99/168 (59%) | `arxiv.org`, `aws.amazon.com`, `cheatsheetseries.owasp.org`, `csrc.nist.gov` (+50 more) |
| `FACTUAL_ACCURACY_GENERAL` | `187` | `preference_pair` | 9/283 (3%) | `climate.nasa.gov`, `pubchem.ncbi.nlm.nih.gov`, `science.nasa.gov`, `www.britannica.com` (+7 more) |
| `FACT_CHECK_GENERAL` | `403` | `preference_pair` | 105/498 (21%) | `oceanservice.noaa.gov`, `pubchem.ncbi.nlm.nih.gov`, `science.nasa.gov`, `whc.unesco.org` (+7 more) |
| `FARE_RULE_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `europa.eu`, `smart-ex.jp`, `www.atpco.net`, `www.eurostar.com` (+3 more) |
| `FINANCIAL_DATA_GENERAL` | `36` | `preference_pair` | 18/36 (50%) | `fred.stlouisfed.org`, `www.finra.org`, `www.investopedia.com`, `www.investor.gov` (+2 more) |
| `FLIGHT_AVAILABILITY_GENERAL` | `12` | `preference_pair` | 12/12 (100%) | `europa.eu`, `www.frankfurt-airport.com`, `www.iata.org`, `www.jfkairport.com` (+1 more) |
| `FRAUD_DETECTION_GENERAL` | `32` | `preference_pair` | 23/32 (72%) | `consumer.ftc.gov`, `developers.circle.com`, `docs.github.com`, `docs.gopluslabs.io` (+12 more) |
| `FRAUD_RISK_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `docs.stripe.com`, `ofac.treasury.gov`, `owasp.org`, `usa.visa.com` (+4 more) |
| `FX_NOW_CAD` | `1` | `truth_source` | truth_source | `public-standards / devnode-attested` |
| `FX_NOW_EUR` | `2` | `truth_source` | truth_source | `api.vatcomply.com`, `cdn.jsdelivr.net`, `api.coinbase.com` |
| `FX_NOW_SEK` | `1` | `truth_source` | truth_source | `public-standards / devnode-attested` |
| `GAME_RESULT_GENERAL` | `35` | `preference_pair` | 18/35 (51%) | `ausopen.com`, `copaamerica.com`, `lolesports.com`, `olympics.com` (+23 more) |
| `GAS_PRICE_GENERAL` | `36` | `preference_pair` | 18/36 (50%) | `docs.arbitrum.io`, `docs.optimism.io`, `docs.polygon.technology`, `eips.ethereum.org` (+5 more) |
| `GRAMMAR_SPELL_CHECK_GENERAL` | `51` | `preference_pair` | 26/124 (21%) | `owl.purdue.edu`, `www.merriam-webster.com` |
| `GRID_POWER_PRICE_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `climate.ec.europa.eu`, `www.caiso.com`, `www.eia.gov`, `www.epexspot.com` (+5 more) |
| `HOTEL_AVAILABILITY_GENERAL` | `12` | `preference_pair` | 12/12 (100%) | `www.ada.gov`, `www.ahla.com`, `www.consumerfinance.gov`, `www.ftc.gov` (+5 more) |
| `IMAGE_CAPTIONING_GENERAL` | `1` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `IMAGE_VERIFICATION_GENERAL` | `16` | `preference_pair` | 15/16 (94%) | `c2pa.org`, `exiftool.org`, `learn.microsoft.com`, `www.bellingcat.com` (+3 more) |
| `INVOICE_LEDGER_RECONCILE_GENERAL` | `36` | `preference_pair` | 24/24 (100%) | `www.ifrs.org` |
| `IP_GEOLOCATION_GENERAL` | `35` | `preference_pair` | 18/35 (51%) | `developer.mozilla.org`, `developers.cloudflare.com`, `developers.google.com`, `geoip.starlinkisp.net` (+13 more) |
| `KEYWORD_EXTRACTION_GENERAL` | `11` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `KYC_BIOMETRIC_LIVENESS_GENERAL` | `8` | `preference_pair` | 8/8 (100%) | `pages.nist.gov`, `www.ibeta.com`, `www.iso.org`, `www.nist.gov` |
| `LANGUAGE_GENERATION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `arxiv.org`, `developers.google.com`, `huggingface.co`, `keepachangelog.com` (+3 more) |
| `LANGUAGE_TRANSLATION_GENERAL` | `62` | `preference_pair` | 38/93 (41%) | `dle.rae.es`, `git-scm.com`, `jisho.org`, `krdict.korean.go.kr` (+11 more) |
| `LIQUIDITY_DEPTH_VERIFY_GENERAL` | `36` | `preference_pair` | 18/36 (50%) | `aerodrome.finance`, `arxiv.org`, `defillama.com`, `docs.1inch.io` (+10 more) |
| `LIVE_PORT_CONGESTION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `gaports.com`, `pancanal.com`, `unctad.org`, `volumes.portoflosangeles.org` (+7 more) |
| `LIVE_SHELF_PRICE_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `commission.europa.eu`, `developers.google.com`, `schema.org`, `www.caa.go.jp` (+3 more) |
| `LLM_OUTPUT_EVALUATION_GENERAL` | `36` | `preference_pair` | 18/36 (50%) | `arxiv.org`, `cheatsheetseries.owasp.org`, `gorilla.cs.berkeley.edu`, `medlineplus.gov` (+2 more) |
| `LOAN_INTEREST_RATE_QUOTE_GENERAL` | `26` | `preference_pair` | 17/26 (65%) | `fiscaldata.treasury.gov`, `fred.stlouisfed.org`, `www.consumerfinance.gov`, `www.federalreserve.gov` (+3 more) |
| `LOGICAL_REASONING_GENERAL` | `199` | `preference_pair` | 161/359 (45%) | `en.wikipedia.org`, `plato.stanford.edu`, `www.nist.gov` |
| `MACRO_ECONOMIC_INDICATOR_GENERAL` | `30` | `preference_pair` | 9/26 (35%) | `data.worldbank.org`, `home.treasury.gov`, `www.bea.gov`, `www.bls.gov` (+3 more) |
| `MALWARE_DETECTION_HASH` | `1` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `MEDIA_AUTHENTICITY_CHECK_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `c2pa.org`, `dataspace.copernicus.eu`, `firstdraftnews.org`, `fotoforensics.com` (+5 more) |
| `MEDIA_FORENSIC_VERIFY_GENERAL` | `10` | `preference_pair` | 9/10 (90%) | `c2pa.org`, `csrc.nist.gov`, `exiftool.org`, `www.nist.gov` |
| `MINING_HASHPRICE_VERIFY_GENERAL` | `34` | `preference_pair` | 25/34 (74%) | `data.hashrateindex.com`, `developer.bitcoin.org`, `mempool.space`, `www.nist.gov` |
| `NEWS_HEADLINES_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `asia.nikkei.com`, `blog.gdeltproject.org`, `hn.algolia.com`, `news.ycombinator.com` (+8 more) |
| `NEWS_SEARCH_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `earthquake.usgs.gov`, `eur-lex.europa.eu`, `mempool.space`, `nvidianews.nvidia.com` (+13 more) |
| `ONCHAIN_METRIC_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `developer.bitcoin.org`, `docs.ens.domains`, `docs.polygon.technology`, `eips.ethereum.org` (+5 more) |
| `ONCHAIN_TX_LOOKUP_GENERAL` | `36` | `preference_pair` | 18/36 (50%) | `developer.bitcoin.org`, `docs.base.org`, `docs.optimism.io`, `docs.safe.global` (+11 more) |
| `OPTIMAL_EXECUTION_ROUTE_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `developers.circle.com`, `docs.1inch.io`, `docs.cow.fi`, `docs.curve.fi` (+10 more) |
| `PACKAGE_STATUS_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `faq.usps.com`, `www.cbp.gov`, `www.dhl.com`, `www.dhl.de` (+5 more) |
| `PAYMENT_METHOD_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `docs.stripe.com`, `www.emvco.com`, `www.europeanpaymentscouncil.eu`, `www.frbservices.org` (+4 more) |
| `PLAGIARISM_DETECTION_GENERAL` | `12` | `preference_pair` | 11/12 (92%) | `publicationethics.org`, `theory.stanford.edu`, `www.ieee.org` |
| `PORT_SCAN_AUDIT_GENERAL` | `3` | `preference_pair` | 2/4 (50%) | `docs.docker.com`, `redis.io`, `www.iana.org`, `www.postgresql.org` |
| `PRODUCT_AUTHENTICITY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `checkcoverage.apple.com`, `emvo-medicines.eu`, `fight-flash-fraud.readthedocs.io`, `organic.ams.usda.gov` (+12 more) |
| `PURCHASE_ORDER_VERIFY_GENERAL` | `36` | `preference_pair` | 18/36 (50%) | `iccwbo.org`, `www.cips.org`, `www.coso.org`, `www.gs1.org` (+4 more) |
| `QUESTION_ANSWERING_GENERAL` | `391` | `preference_pair` | 0/467 (0%) | `pubchem.ncbi.nlm.nih.gov` |
| `REGRESSION_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `docs.openzeppelin.com`, `docs.pytest.org`, `git-scm.com`, `google.github.io` (+8 more) |
| `REGULATORY_FILING_MONITOR_GENERAL` | `32` | `preference_pair` | 23/32 (72%) | `www.federalregister.gov`, `www.sec.gov` |
| `RESEARCH_QUERY_GENERAL` | `30` | `preference_pair` | 21/30 (70%) | `aws.amazon.com`, `clinicaltrials.gov`, `csrc.nist.gov`, `eips.ethereum.org` (+11 more) |
| `RESEARCH_SYNTHESIS_GENERAL` | `36` | `preference_pair` | 18/36 (50%) | `arxiv.org`, `developer.mozilla.org`, `developers.cloudflare.com`, `ethereum.org` (+18 more) |
| `RETURN_POLICY_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `docs.stripe.com`, `europa.eu`, `www.consumerreports.org`, `www.ftc.gov` (+2 more) |
| `ROUTE_ETA_GENERAL` | `25` | `preference_pair` | 25/25 (100%) | `router.project-osrm.org` |
| `SANCTIONS_SCREENING_MATCH_GENERAL` | `32` | `preference_pair` | 23/32 (72%) | `home.treasury.gov`, `ofac.treasury.gov`, `sanctionssearch.ofac.treas.gov`, `www.bis.gov` (+4 more) |
| `SATELLITE_IMAGERY_ANALYSIS_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `custom-scripts.sentinel-hub.com`, `dataspace.copernicus.eu`, `globalfishingwatch.org`, `sentinels.copernicus.eu` (+4 more) |
| `SECURITY_REVIEW_GENERAL` | `36` | `preference_pair` | 27/36 (75%) | `cheatsheetseries.owasp.org`, `csrc.nist.gov`, `datatracker.ietf.org`, `developer.mozilla.org` (+10 more) |
| `SEMANTIC_SIMILARITY_GENERAL` | `51` | `preference_pair` | 60/120 (50%) | `www.rfc-editor.org` |
| `SENSOR_TELEMETRY_VERIFY_GENERAL` | `20` | `preference_pair` | 20/20 (100%) | `earthquake.usgs.gov` |
| `SENTIMENT_ANALYSIS_GENERAL` | `257` | `preference_pair` | 58/236 (25%) | `aclanthology.org`, `arxiv.org`, `clinicaltrials.gov`, `consumer.ftc.gov` (+15 more) |
| `SERVER_UPTIME_MONITOR_GENERAL` | `1` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `SHIPMENT_DELAY_RISK_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `unctad.org`, `vat-one-stop-shop.ec.europa.eu`, `www.bis.gov`, `www.cbp.gov` (+9 more) |
| `SHIP_RATE_ETA_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `iccwbo.org`, `unctad.org`, `www.dhl.com`, `www.fedex.com` (+6 more) |
| `SKU_IN_STOCK_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `schema.org`, `www.gs1.org`, `www.rfc-editor.org` |
| `SLA_COMPLIANCE_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `csrc.nist.gov`, `sre.google`, `www.atlassian.com`, `www.rfc-editor.org` |
| `SMART_CONTRACT_AUDIT_GENERAL` | `1` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `SOCIAL_BOT_DETECTION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `arxiv.org`, `botometer.osome.iu.edu`, `help.x.com`, `osome.iu.edu` (+2 more) |
| `SPEECH_TO_TEXT_GENERAL` | `10` | `preference_pair` | 10/10 (100%) | `arxiv.org`, `cdn.openai.com`, `github.com`, `huggingface.co` (+3 more) |
| `SPORTS_SCORE_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `corporate.bwfbadminton.com`, `lolesports.com`, `official.nba.com`, `operations.nfl.com` (+13 more) |
| `SQL_GENERATION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `www.postgresql.org` |
| `SSL_VERIFICATION_CERT` | `2` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `STOCK_PRICE_US_EQUITY` | `2` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `STORM_ALERT_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `docs.oasis-open.org`, `www.cwa.gov.tw`, `www.jma.go.jp`, `www.meteoalarm.org` (+4 more) |
| `SUMMARIZATION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `csrc.nist.gov`, `developers.cloudflare.com`, `digital-strategy.ec.europa.eu`, `docs.python.org` (+14 more) |
| `TASK_COMPLETION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `arxiv.org`, `csrc.nist.gov`, `git-scm.com`, `google.github.io` (+4 more) |
| `TASK_EXECUTION_QUALITY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `arxiv.org`, `cheatsheetseries.owasp.org`, `developers.google.com`, `docs.pytest.org` (+9 more) |
| `TELEGRAPH_KNOWLEDGE_GENERAL` | `18` | `preference_pair` | 11/18 (61%) | `anjoman.ai`, `github.com` |
| `TEXT_AUTHENTICITY_CHECK_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `arxiv.org`, `csrc.nist.gov`, `en.wikipedia.org`, `genai.owasp.org` (+6 more) |
| `TEXT_CLASSIFICATION_GENERAL` | `132` | `preference_pair` | 9/158 (6%) | `csrc.nist.gov`, `developers.google.com`, `docs.github.com`, `gdpr-info.eu` (+12 more) |
| `TEXT_GENERATION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `cbea.ms`, `developer.apple.com`, `developer.mozilla.org`, `developers.google.com` (+7 more) |
| `TEXT_SUMMARIZATION_GENERAL` | `22` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `TEXT_TO_SPEECH_GENERAL` | `10` | `preference_pair` | 10/10 (100%) | `arxiv.org`, `www.itu.int`, `www.speech.cs.cmu.edu`, `www.w3.org` |
| `THREAT_INTELLIGENCE_INDICATOR` | `1` | `preference_pair` | 1/2 (50%) | `developers.google.com`, `feodotracker.abuse.ch`, `www.cisa.gov` |
| `THREAT_IP_REPUTATION_GENERAL` | `3` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `TOKEN_HOLDER_COUNT_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `developers.circle.com`, `docs.gopluslabs.io`, `docs.lido.fi`, `dune.com` (+4 more) |
| `TOKEN_TOTAL_SUPPLY_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `developers.circle.com`, `docs.openzeppelin.com`, `eips.ethereum.org`, `en.bitcoin.it` (+7 more) |
| `TRANSACTION_RISK_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `docs.stripe.com`, `eips.ethereum.org`, `ethereum.org`, `ofac.treasury.gov` (+7 more) |
| `TRAVEL_DISRUPTION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `europa.eu`, `nasstatus.faa.gov`, `www.eurostar.com`, `www.faa.gov` (+6 more) |
| `TRAVEL_TRANSIT_LOCK_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `www.aa.com`, `www.aci.aero`, `www.ahla.com`, `www.amtrak.com` (+8 more) |
| `TVL_LOOKUP_GENERAL` | `38` | `preference_pair` | 21/30 (70%) | `api.llama.fi`, `defillama.com`, `docs.llama.fi` |
| `TWITTER_SEARCH_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `docs.x.com`, `firstdraftnews.org`, `help.x.com` |
| `URL_SAFE_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `cheatsheetseries.owasp.org`, `developers.cloudflare.com`, `developers.google.com`, `docs.github.com` (+9 more) |
| `URL_SCAN_VERDICT` | `1` | `preference_pair` | truth_source | `public-standards / devnode-attested` |
| `VALIDATOR_PERFORMANCE_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `clientdiversity.org`, `docs.obol.org`, `eips.ethereum.org`, `eth2book.info` (+4 more) |
| `VENDOR_VERIFY_GENERAL` | `30` | `preference_pair` | 21/30 (70%) | `aws.amazon.com`, `content.naic.org`, `ec.europa.eu`, `find-and-update.company-information.service.gov.uk` (+14 more) |
| `VESSEL_TELEMETRY_VERIFY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `globalfishingwatch.org`, `ofac.treasury.gov`, `www.imo.org`, `www.itu.int` (+5 more) |
| `VIDEO_VERIFICATION_GENERAL` | `12` | `preference_pair` | 11/12 (92%) | `c2pa.org`, `developer.chrome.com`, `ffmpeg.org`, `www.bellingcat.com` (+2 more) |
| `VULNERABILITY_TRIAGE_GENERAL` | `28` | `preference_pair` | 18/27 (67%) | `github.com`, `nvd.nist.gov` |
| `WALLET_BALANCE_CHECK_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `developers.circle.com`, `developers.tron.network`, `docs.aave.com`, `docs.base.org` (+8 more) |
| `WAREHOUSE_INVENTORY_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `www.ascm.org`, `www.fda.gov`, `www.gs1.org`, `www.iso.org` (+1 more) |
| `WASH_TRADING_DETECTION_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `arxiv.org`, `defillama.com`, `docs.flashbots.net`, `www.binance.com` (+5 more) |
| `WEATHER_CHECK_TEMPERATURE` | `3` | `truth_source` | truth_source | `public-standards / devnode-attested` |
| `WEATHER_FORECAST_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `oceanservice.noaa.gov`, `open-meteo.com`, `rapidrefresh.noaa.gov`, `www.cwa.gov.tw` (+6 more) |
| `WEATHER_FORECAST_VERIFY_GENERAL` | `34` | `preference_pair` | 12/34 (35%) | `archive-api.open-meteo.com`, `cds.climate.copernicus.eu`, `open-meteo.com`, `www.cawcr.gov.au` (+5 more) |
| `WEB_SEARCH_GENERAL` | `18` | `preference_pair` | 9/18 (50%) | `arxiv.org`, `dailymed.nlm.nih.gov`, `developers.google.com`, `devguide.python.org` (+10 more) |
