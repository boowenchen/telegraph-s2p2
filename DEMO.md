# Walkthrough & Live Demo (`v2.0-demo`)

- **Demo Video (`v2.0-demo`, 2m 45s, 1280×720 MP4, recorded `2026-12-22`)**: [`telegraph-s2p2-demo-v2.mp4`](https://github.com/boowenchen/telegraph-s2p2/releases/tag/v2.0-demo)
- **Wallet (Sepolia)**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **Miner Edge Runtime**: `https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev`
- **Evaluator Runtime**: `https://t2.sidecoo.com/health`

*(The video was recorded on `2026-12-22` at 67 miners / 4,441 eval rows / 3 MCP dates; live metrics as of `2026-12-24 UTC` are summarized below.)*

## 1. Track 01 — 68 Submitted Miners (`65` Active · `3` Pending)

Hosted on Cloudflare Workers (`89/89` HTTP 200 smoke checks, `14/14` anti-fabrication checks, `$0.01` test USDC floor), covering finance, crypto/DeFi, regulatory filings, US OFAC SDN + Chainalysis + UN sanctions, NVD/OSV/EPSS/KEV security triage, biomedical literature, weather/air quality, and deterministic verifiers. Five synthesis/review routes (`/m/wiki-factcheck`, `/m/biomed-pubmed`, `/m/epmc-synthesis`, `/m/code-review`, `/m/depsdev-sec`) use Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fast`, free tier) after upstream retrieval with deterministic fallback.

```bash
curl -s https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/health
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/sec-xbrl?ticker=AAPL"
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/cve-github?question=Triage+CVE-2024-3094"
```

## 2. Telegraph MCP (`v2.4.4`) Multi-Day Consumption

Funded with `$10.00` Sepolia test USDC escrow (`tx 0xd9c34027d6816d909c24860bf8955c05130241d03f3f72a005ca7378a789b5f5`), covering **4 distinct UTC dates** (`2026-12-20`, `2026-12-21`, `2026-12-22`, `2026-12-24 UTC`) with redacted transcripts in [`mcp-evidence/`](mcp-evidence/).

## 3. Track 02 — Active Champion (`#1825`) + 26 Pending Challengers (`t2.sidecoo.com`)

- **Active Champion**: `#1825 IMAGE_CAPTIONING` (`22/27 = 81.48%` on live devnode; permanent mirror at `https://t2.sidecoo.com/run/IMAGE_CAPTIONING`).
- **Pending Challengers (`26`)**: 3 Wave 5 open-benchmark adapters (`#1955, #1958, #1972`), 19 domain adapters (`#2072–#2090`), and 4 high-gain hard-domain adapters (`#2093 CODE_GENERATION` `+20.0%`, `#2094 VULNERABILITY_TRIAGE` `+26.0%`, `#2102 LOAN_INTEREST_RATE_QUOTE` `+26.0%`, `#2122 URL_SCAN` `+47.0%`), all served via permanent Cloudflare Named Tunnel `https://t2.sidecoo.com`.

## 4. Track 03 — `4,660` Live Eligible/Admitted Rows Across `142/142` Intents

Live devnode readback confirms **`4,660` active rows across all `142` canonical intents (100% coverage)** (`4,158` curated primary set; `2,059` strict anti-shortcut core in [`track3/CURATED-CLAIM.md`](track3/CURATED-CLAIM.md)) with zero raw prompts or answers published.

## 5. Economics & Reproducibility

- **Capital Spent**: `$0.00 USD` (Sepolia testnet + Cloudflare Workers/AI free tier + Cloudflare Named Tunnel + local RTX 3060 Ti).
- **Live Verification**: `python3 verify.py --judge`.
