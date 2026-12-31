# Walkthrough & Live Demo (`v2.0-demo`)

- **Demo Video (`v2.0-demo`, 2m 45s, 1280×720 MP4, recorded `2026-12-22`)**: [`telegraph-s2p2-demo-v2.mp4`](https://github.com/boowenchen/telegraph-s2p2/releases/tag/v2.0-demo)
- **Wallet (Sepolia)**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B`
- **Miner Edge Runtime**: `https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev`
- **Evaluator Runtime**: `https://t2.sidecoo.com/health` (Oracle Cloud Phoenix ARM64, ABI 4 `adapterexec`)

*(The `v2.0-demo` video was recorded on `2026-12-22` at 67 miners / 1 champion / 4,441 eval rows / 3 MCP dates. Below is the verified live production state as of `2026-12-31 UTC`.)*

## 1. Track 01 — `124` Active Miners Across `123–126` Scored Intents (`#3` Globally)

Hosted on a single Cloudflare Workers edge runtime (`138` live routes, `$0.01` test USDC floor, `0` disqualified, `0` YAML hash mismatches), achieving **`#3` globally in Epoch 317 (`45.53` pts, `126/130` intents) and Epoch 318 (`44.43` pts, `123/128` intents, `17` rank-1 seats)**. All `124/124` active miners are synced on Anjoman (`130` `MINER` submissions).

```bash
curl -s https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/health
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/sec-xbrl?ticker=AAPL"
curl -s "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev/m/cve-github?question=Triage+CVE-2024-3094"
```

## 2. Track 02 — `29` Active Champions + `219` Queued Challengers (`134/134` Full Intent Coverage)

All `480` registered LoRA-v2 adapters target pinned foundation `minicheck-deberta-v3-large-512-with-ref-v1`, pass `0-ULP` bit-exact ABI 4 `adapterexec` verification on Oracle Cloud Phoenix ARM64 (`https://t2.sidecoo.com`, `foundation_engine.wasm` `95436331...`), and match their on-chain Ethereum Keccak-256 hashes (`0` mismatches). Currently **`#3` globally with `29` active Champions** plus the **network's largest pending queue (`219` adapters: `49 v14` + `72 v17` + `98 v18`)**, achieving **`134/134` (`100%`) intent coverage** and **2-brain orthogonal defense on `29/29` champions**. All `480/480` are synced on Anjoman (`480` `WASM` submissions).

## 3. Track 03 — `14,118` Active / `55,881` Total Eval Rows Across `142/142` Intents (`#2` Globally)

Live devnode readback confirms **`#2` globally** with **`14,118` active (`eligible + admitted`) rows**, **`55,881` total submitted** (`40,639` graduating in quarantine), **`1.99%` lifetime reject rate**, **`142/142` (`100%`) canonical intent coverage**, and **`185/185 = 100.00%`** live upstream API cross-verification ([`track3/live_audit.json`](track3/live_audit.json)). All active rows are continuously synced on Anjoman (`14,110+` `EVAL` entries), with zero raw prompts or answers published.

## 4. Track 04 — Smart Contract Security (Private Disclosure Only)

Three Foundry-verified security advisories (1 Critical, 1 High, 1 Medium) were privately submitted through GitHub Security Advisories on `telegraphprotocol/telegraph-contracts` per `SECURITY.md` and `AUDIT_GUIDE.md` (zero public disclosure).

## 5. Telegraph MCP Multi-Day Consumption & Reproducibility

Funded with `$10.00` Sepolia test USDC escrow (`tx 0xd9c34027d6816d909c24860bf8955c05130241d03f3f72a005ca7378a789b5f5`), spanning **7 distinct UTC dates** (`2026-12-20` through `2026-12-31 UTC`, including an official **Claude Code** Integrations-page MCP session), with redacted transcripts in [`mcp-evidence/`](mcp-evidence/).

- **Real Capital Spent**: `$0.00 USD` (Sepolia testnet + free/granted tiers).
- **One-Command Audit**: `python3 verify.py --judge`.
