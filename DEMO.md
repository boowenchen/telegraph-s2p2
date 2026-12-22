# Telegraph Protocol Season II · Part 2 — Walkthrough & Live Demo Evidence (`v2.0-demo`)

- **Demo Video (`v2.0-demo`, 2m 45s, 1280×720 MP4)**: [`telegraph-s2p2-demo-v2.mp4` (Release `v2.0-demo`)](https://github.com/boowenchen/telegraph-s2p2/releases/tag/v2.0-demo)
- **Submitter Wallet (Sepolia)**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **Live Edge Runtime (68 routes)**: `https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev`
- **Track 02 Permanent Evaluator Endpoint**: `https://t2.sidecoo.com/health`

## 1. Track 01 — 67 Distinct Zero-Key Public-API & Deterministic Miners (`#6597–#6892`)

67 distinct zero-key miners running on Cloudflare Workers (`worker/index.js`, `25/25` live regression tests passing, `0` disqualified) at the `$0.01` test USDC floor (`minPriceUsdc=10000`), achieving **5 Top-3s and 13 Top-10s (`0.9108` non-zero mean) in Epoch 249**.

```bash
# Edge runtime health (67 miners + /health)
curl -s https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/health

# Live edge queries (financial XBRL, air quality, deterministic invoice reconciliation, fact-check)
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/sec-xbrl?ticker=AAPL"
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/air-quality?location=Tokyo"
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/fx-frankfurter?from=USD&to=EUR&amount=100"
```

## 2. Telegraph MCP (`v2.4.4`) Multi-Day Real Consumption (3 Distinct UTC Dates)

Funded with `$10.00` Sepolia test USDC escrow (`tx 0xd9c34027d6816d909c24860bf8955c05130241d03f3f72a005ca7378a789b5f5`), spanning **3 distinct UTC dates** (`2026-12-20`, `2026-12-21`, `2026-12-22 UTC`) with `27/27` tool calls succeeding and zero secrets logged (`mcp-evidence/`).

## 3. Track 02 — Live On-Chain Champion (`#1825`) + 4 Shipped Wave 5 Public-Benchmark Adapters (`#1940, #1955, #1958, #1966`)

- **Live On-Chain Champion**: `#1825 IMAGE_CAPTIONING` promoted on devnode head-to-head evaluation (`22/27 = 81.48%`, dethroning the incumbent!).
- **Wave 5 Public-Benchmark Series (`https://t2.sidecoo.com`)**: 4 of 6 adapters passed our frozen 5-part blind gate (`BLiMP` `+49.0%` / `p=1.40e-41`, `VitaminC Fact-Check` `+42.0%` / `p=1.19e-42`, `VitaminC Content-Verify` `+17.2%` / `p=9.46e-18`, `RAID AI-Detection` `+56.0%` / `p=2.21e-28`, all with **+8.0% to +15.7% General Guard gain**), bit-exact verified on `t2.sidecoo.com` and registered on Sepolia (`#1940`, `#1955`, `#1958`, `#1966`). Two additional benchmarks (`FinQA`, `HumanEvalPack`) were honestly held back under our frozen `>= 80%` release gate ([`track2/WAVE5-REPORT.md`](track2/WAVE5-REPORT.md)).

## 4. Track 03 — `4,441` Pure `eligible` Rows Across `137/137` Intents (100% Catalog Coverage)

Live devnode readback confirms **`4,441` pure `eligible` rows** across all **`137/137`** active canonical intents (`3.85%` overall rejection rate), including **32 keyless `truth_source` YAMLs**, 4 unlocked `<3`-submitter pools, and whole-corpus `ref-overlap` neutralized to **`44.71%`** (`chosen == truth` = `0.51%`, zero raw prompt leaks). Full audit: [`track3/PROVENANCE.md`](track3/PROVENANCE.md), [`track3/shortcut_audit.json`](track3/shortcut_audit.json), [`INTEGRITY.md`](INTEGRITY.md).

## 5. Economics & Reproducibility

- **Real Capital Spent**: `$0.00 USD` (Sepolia testnet + Cloudflare Workers free tier + Cloudflare Named Tunnel + local RTX 3060 Ti).
- **One-Command Audit**: Run `python3 verify.py --judge` to independently verify all 3 tracks, live endpoints, Keccak-256 hashes, and MCP transcripts in under 3 minutes.
