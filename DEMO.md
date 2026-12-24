# Telegraph Protocol Season II · Part 2 — Walkthrough & Live Demo Evidence (`v2.0-demo`, Updated `2026-12-24 UTC`)

- **Demo Video (`v2.0-demo`, 2m 45s, 1280×720 MP4, recorded `2026-12-22`)**: [`telegraph-s2p2-demo-v2.mp4` (Release `v2.0-demo`)](https://github.com/boowenchen/telegraph-s2p2/releases/tag/v2.0-demo)
- **Submitter Wallet (Sepolia)**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **Live Edge Runtime (`88` miner routes + `/health`)**: `https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev`
- **Track 02 Permanent Evaluator Endpoint**: `https://t2.sidecoo.com/health`

*(Note: The video artifact was recorded on `2026-12-22` at 67 miners / 4,441 eval rows / 3 MCP dates. Current live metrics as of `2026-12-24 UTC` are updated below.)*

## 1. Track 01 — 84 Active Anjoman Submissions (`89` On-Chain `#6597–#7114`, `5` Zero-Source Shells Withdrawn)

- Live devnode snapshot (`2026-12-24 UTC`): `63 active / 16 pending / 10 rejected` (`0 disqualified`); `89/89` edge smoke PASS and `14/14` adversarial anti-fabrication probes PASS.
- 5 zero-datasource Wave 5 shells (`#7093, #7098, #7104, #7109, #7110`) were proactively withdrawn from Anjoman, and 15 miners were updated on-chain with exact devnode scoring fields, US OFAC SDN + Chainalysis + UN sanctions screening, and FIRST EPSS + CISA KEV CVE triage.
- 4 judgment routes (`/m/wiki-factcheck`, `/m/biomed-pubmed`, `/m/epmc-synthesis`, `/m/code-review`) use Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fast`, free tier) strictly for evidence-grounded synthesis after authoritative retrieval, with deterministic fallback.

```bash
curl -s https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/health
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/sec-xbrl?ticker=AAPL"
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/cve-github?question=Triage+CVE-2024-3094"
```

## 2. Telegraph MCP (`v2.4.4`) Multi-Day Real Consumption (4 Distinct UTC Dates)

Funded with `$10.00` Sepolia test USDC escrow (`tx 0xd9c34027d6816d909c24860bf8955c05130241d03f3f72a005ca7378a789b5f5`), spanning **4 distinct UTC dates** (`2026-12-20`, `2026-12-21`, `2026-12-22`, `2026-12-24 UTC`) with zero secrets logged (`mcp-evidence/`).

## 3. Track 02 — Live On-Chain Champion (`#1825`) + 24 Active Permanent-Endpoint Challengers (`t2.sidecoo.com`)

- **Live On-Chain Champion**: `#1825 IMAGE_CAPTIONING` (`22/27 = 81.48%`). Original quick-tunnel URL expired; identical bit-exact artifact is permanently hosted at `https://t2.sidecoo.com/run/IMAGE_CAPTIONING`.
- **Active Pending Challengers (`24`)**: 5 Wave 5 public-benchmark (`#1955, #1958, #1966, #1972, #1973`) + 19 permanent-endpoint challengers (`#2072–#2090`).
- **Honest Withdrawals**: `#1940 GRAMMAR_SPELL_CHECK` (rejected `0/15` on devnode) and `#1978 FRAUD_DETECTION` (`1/10` on independent natural-format probe) were withdrawn from Anjoman.

## 4. Track 03 — `4,649` Live `eligible` Rows · `4,147` Self-Audited Claim

Live devnode readback confirms **`4,649` `eligible` rows across `137` intents** (`7,048` submitted; `1,975` quarantine; `414` rejected; `5` submitted intents currently at `0` eligible rows and not claimed). Our self-audited claim statement ([`track3/CURATED-CLAIM.md`](track3/CURATED-CLAIM.md)) claims **`4,147` verified `eligible` rows** (`2,048` strict anti-shortcut Waves 7–9 core), proactively excluding `502` legacy Day-1 rows and transparently reporting per-wave shortcut regimes and Wave 9's `14` rejections.

## 5. Economics & Reproducibility

- **Real Capital Spent**: `$0.00 USD` (Sepolia testnet + Cloudflare Workers/AI free tier + Cloudflare Named Tunnel + local RTX 3060 Ti).
- **One-Command Audit**: Run `python3 verify.py --judge` to independently verify all 3 tracks, live endpoints, Keccak-256 hashes, and MCP transcripts.
