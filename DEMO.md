# Telegraph Protocol Season II · Part 2 — Walkthrough & Live Demo Evidence

- **Demo Video (2m 45s, 1280×720 MP4)**: [`telegraph-s2p2-demo.mp4` (Release `v1.0-demo`)](https://github.com/boowenchen/telegraph-s2p2/releases/tag/v1.0-demo)
- **Submitter Wallet (Sepolia)**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **Live Edge Runtime**: `https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev`

## 1. Track 01 — 35 Distinct Zero-Key Public-API Miners (`id=6597–6631`)

All 35 miners run on Cloudflare Workers (`worker/index.js`, 36/36 HTTP 200 smoke test, 35/35 `/registrations/validate` PASS) at the `$0.01` test USDC floor (`minPriceUsdc=10000`).

```bash
# Edge runtime health
curl -s https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/health

# Live queries against active miners
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/fx-frankfurter?from=USD&to=EUR&amount=100"
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/defillama-tvl?protocol=aave"
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/btc-hashprice?block_height=870000"
```

## 2. Telegraph MCP (`v2.4.3`) Multi-Day Real Consumption

Funded with `$10.00` Sepolia test USDC escrow (`tx 0xd9c34027d6816d909c24860bf8955c05130241d03f3f72a005ca7378a789b5f5`), spanning **2 distinct UTC dates** with 18/18 tool calls succeeding and zero secrets logged:
- **Day 1 (`2026-12-20 UTC`)**: [`mcp-evidence/2026-12-20-utc-mcp-wallet.json`](mcp-evidence/2026-12-20-utc-mcp-wallet.json) — 5 paid ranked `telegraph_ask` queries + `telegraph_account` reconciliation.
- **Day 2 (`2026-12-21 UTC`)**: [`mcp-evidence/2026-12-21-utc-mcp-wallet.json`](mcp-evidence/2026-12-21-utc-mcp-wallet.json) — `telegraph_find_miners` (14 active `bc-s2p2-*`), 3 paid ranked `telegraph_ask` queries, and 3 direct paid `telegraph_ask_miner` queries (`6597`, `6599`, `6604`).

## 3. Track 02 — 6 Bit-Exact Verified LoRA-v2 Adapters (`id=1762–1767`)

Trained on RTX 3060 Ti against pinned foundation `ec915083f2861de46875bfafee1a9c93070d81d71a91cb22689a4adb4705b726` (`rank=8, alpha=16, max_tokens=512`), 6/6 `--check-data` PASS (`81.3%–100.0%` held-out validation), double-scored bit-exact via `adapterexec` (`adapters/*.verify.json`), and served with HTTP 200 chunked RFC-8259 whitespace keepalive + HTTP 405 GET probe parity to eliminate Cloudflare 100-second idle disconnects on 30-item batches.

## 4. Track 03 — Evaluation Pool Material (`502 eligible` / `39` Intents)

Live devnode readback: `508` submitted, `502` `eligible`, `3` `rejected`, `3` `superseded` (`0.59%` rejection rate), including unlocking `<3`-submitter pools `CREDIT_SCORE_VERIFY_GENERAL` and `EMBEDDING_GENERATION_GENERAL` plus keyless `truth_source` YAMLs. Non-raw inventory only: [`track3/inventory.json`](track3/inventory.json).

## 5. Costs & Limitations

- **Costs**: `$0.00` real capital (Sepolia testnet + Cloudflare Workers free tier + 35 zero-key authoritative public APIs + local RTX 3060 Ti).
- **Limitations**: Upstream public rate limits (NCBI 3 req/s, Mempool.space stalls) are mitigated with automatic Europe PMC and Blockstream/Blockchain.info fallbacks; local single-slot WSL2 `adapterexec` takes ~5m22s per 30-item batch (mitigated with chunked keepalive); Track 02 adapters `1762–1767` await the next seed epoch rollover for head-to-head validation scoring.
