# Telegraph Protocol Season II · Part 2 — Walkthrough & Live Demo Evidence

- **Demo Video (`v1.1-demo`, 2m 45s, 1280×720 MP4)**: [`telegraph-s2p2-demo.mp4` (Release `v1.1-demo`)](https://github.com/boowenchen/telegraph-s2p2/releases/tag/v1.1-demo)
- **Submitter Wallet (Sepolia)**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **Live Edge Runtime**: `https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev`

## 1. Track 01 — 59 Distinct Zero-Key Public-API Miners (`id=6597–6631, 6739–6750, 6799–6810`)

All 59 miners run on Cloudflare Workers (`worker/index.js`, 60/60 HTTP 200 smoke test including `/health`, 59/59 `/registrations/validate` PASS, 25/25 regression tests passing) at the `$0.01` test USDC floor (`minPriceUsdc=10000`).

```bash
# Edge runtime health
curl -s https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/health

# Live queries against active miners
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/fx-frankfurter?from=USD&to=EUR&amount=100"
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/defillama-tvl?protocol=aave"
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/btc-hashprice?block_height=870000"
```

## 2. Telegraph MCP (`v2.4.4`) Multi-Day Real Consumption (3 Distinct UTC Dates)

Funded with `$10.00` Sepolia test USDC escrow (`tx 0xd9c34027d6816d909c24860bf8955c05130241d03f3f72a005ca7378a789b5f5`), spanning **3 distinct UTC dates** with 27/27 tool calls succeeding and zero secrets logged:
- **Day 1 (`2026-12-20 UTC`, `v2.4.3`)**: [`mcp-evidence/2026-12-20-utc-mcp-wallet.json`](mcp-evidence/2026-12-20-utc-mcp-wallet.json) — 5 paid ranked `telegraph_ask` queries + `telegraph_account` reconciliation.
- **Day 2 (`2026-12-21 UTC`, `v2.4.3`)**: [`mcp-evidence/2026-12-21-utc-mcp-wallet.json`](mcp-evidence/2026-12-21-utc-mcp-wallet.json) — `telegraph_find_miners`, 3 paid ranked `telegraph_ask` queries, and 3 direct paid `telegraph_ask_miner` queries (`6597`, `6599`, `6604`).
- **Day 3 (`2026-12-22 UTC`, `v2.4.4`)**: [`mcp-evidence/2026-12-22-utc-mcp-wallet.json`](mcp-evidence/2026-12-22-utc-mcp-wallet.json) — `telegraph_find_miners` (34 active `bc-s2p2-*`), 3 paid ranked `telegraph_ask` queries, and 3 direct paid `telegraph_ask_miner` hits on Wave 2/3 active miners (`6739`, `6808`, `6805`).

## 3. Track 02 — 14 Pending Bit-Exact Verified LoRA-v2 Challengers (5 Verified Head-to-Head PK Winners)

Trained on RTX 3060 Ti against pinned foundation `ec915083f2861de46875bfafee1a9c93070d81d71a91cb22689a4adb4705b726` (`max_tokens=512`), 100% `--check-data` PASS, double-scored bit-exact via `adapterexec` (`adapters/*.verify.json`), locally head-to-head PK gated via `track2/compare.py` (`1893–1897` beat downloaded incumbents by `+5.88%` to `+16.67%`, `adapters/*.pk.json`), and served with HTTP 200 chunked RFC-8259 whitespace keepalive + HTTP 405 GET probe parity + validator-safe request/queue limits.

## 4. Track 03 — Evaluation Pool Material (`2,601 eligible` / `119` Distinct Intents = 100% Platform Coverage)

Live devnode readback: `2,607` submitted, `2,601` `eligible`, `3` `rejected`, `3` `superseded` (`0.12%` rejection rate) across **`119` distinct intents (100% of all `112` active canonical judgment intents)**, unlocking 4 `<3`-submitter pools (`CREDIT_SCORE_VERIFY_GENERAL`, `EMBEDDING_GENERATION_GENERAL`, `DOCUMENT_AUTHENTICITY_GENERAL`, `RESEARCH_SYNTHESIS_GENERAL`) plus keyless `truth_source` YAMLs. Non-raw inventory & provenance only: [`track3/inventory.json`](track3/inventory.json), [`track3/PROVENANCE.md`](track3/PROVENANCE.md), [`INTEGRITY.md`](INTEGRITY.md).

## 5. Costs & Limitations

- **Costs**: `$0.00` real capital (Sepolia testnet + Cloudflare Workers free tier + 59 zero-key authoritative public APIs + local RTX 3060 Ti).
- **Limitations**: Upstream public rate limits (NCBI 3 req/s, Mempool.space stalls, single-upstream 429s) are mitigated with short 15–60s isolate TTL caches and multi-upstream failovers; local single-slot WSL2 `adapterexec` takes ~5m22s per 30-item batch (mitigated with chunked keepalive and bounded queue limits); Track 02 Wave 2–3 adapters await the next seed epoch rollover for head-to-head validation scoring.
