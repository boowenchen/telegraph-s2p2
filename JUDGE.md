# Judge Verification Guide — Telegraph Protocol Season II · Part 2

**Builder**: `boowenchen` (Discord `bowen0715`) · **Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B` · **Network**: Ethereum Sepolia (`11155111`) · **Diamond**: `0x72a70e949362670Bf8bceAd24eFC5b8f950aa08b` · **Anjoman Badges**: 5× Diamond (`Vanguard 27`, `Arena Champion 29`, `Grand Champion 29`, `Quartermaster 134`, `Sharpshooter 0.9991`)

---

## 1. One-Command Verification (`python3 verify.py --judge`)

```bash
git clone https://github.com/boowenchen/telegraph-s2p2.git
cd telegraph-s2p2
python3 verify.py --judge
```

Zero pip installs and zero API keys required. The script performs fail-closed live checks across all three main tracks plus MCP evidence:

1. **Track 01 — Miners (`124` active miners · `#3` globally in Epochs 317 & 318 · `130` Anjoman `MINER` entries)**:
   - Checks Cloudflare Workers `/health` (`routes = 138`) and runs 26 live probes covering anti-fabrication (`UNVERIFIED` when order/tracking/SKU/PO facts are omitted), OFAC SDN + Chainalysis + UN sanctions screening, NVD + OSV/GHSA + FIRST EPSS + CISA KEV CVE triage, SEC XBRL, Open-Meteo AQI, NOAA alerts, ASX live equities, GLEIF corporate registry, Feodo IP threat intel, code-patch verification, and strict HTTP `400` validation.
   - Verifies live on-chain registration status (`124` active, `0` disqualified, `0` YAML hash mismatches) across `devnode.telegraphprotocol.com/api/miners/{id}` and live epoch standings (`Epoch 317: 45.53 pts #3, 126/130 intents`; `Epoch 318: 44.43 pts #3, 123/128 intents, 17 rank-1s`).
   - Model disclosure (`$0` free-tier stack): Routes requiring synthesis or verification use Google AI Studio (`gemini-3.1-flash-lite` -> `gemini-3.5-flash-lite`, `thinkingBudget: 0`), Groq (`openai/gpt-oss-120b`), OpenRouter free pool (550B multi-model rotation), and Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fast` -> `@cf/meta/llama-3.2-3b-instruct`, `@cf/baai/bge-small-en-v1.5`), with deterministic rule-based fallback.
2. **Track 02 — Evaluator Adapters (`29` active Champions + `219` pending challengers · `480/480` Anjoman `WASM` entries)**:
   - Confirms **`29` live on-chain Champions** (`#3` globally, `14.5×` `#4`) plus the **network's largest pending queue (`219`: `49 v14` + `72 v17` `#3243–#3319` + `98 v18` `#3323–#3430`)**, achieving **`134 / 134` (`100%`) intent coverage** and **2-brain orthogonal defense on `29/29` champions**.
   - Recomputes Ethereum Keccak-256 (`0x01` domain separator) for every local `.safetensors` file and matches against both `adapters/registered-adapters.json` and live on-chain `wasm_hash` (`0 / 480` mismatches).
   - Verifies live health of `https://t2.sidecoo.com/health` (Oracle Cloud Phoenix ARM64 `adapterexec` ABI 4 runtime, `foundation_engine.wasm` SHA-256 `95436331...`, `0-ULP` parity).
3. **Track 03 — Evaluation Pool (`14,118` live eligible/admitted · `55,881` total · `142/142` intents · `#2` globally)**:
   - Paginates live `devnode.telegraphprotocol.com/api/evalpool/submissions/mine` to confirm **`14,118` active rows**, **`1.99%` lifetime reject rate**, **`142/142` (`100%`) canonical intent coverage**, and **`14,110+` synced Anjoman `EVAL` entries** (`0` raw text published).
   - Independent live upstream verification receipt in [`track3/live_audit.json`](track3/live_audit.json): **`185 / 185 = 100.00%`** verified match (`0` mismatches) across 7 authoritative public APIs (`mempool.space`, `GLEIF`, `Frankfurter/ECB`, `Open-Meteo ERA5`, `CISA KEV`, `SEC EDGAR`, `ESPN`).
4. **Track 04 — Smart Contract Security (`3` Private Advisories)**:
   - Three Foundry-verified findings (`1 Critical`, `1 High`, `1 Medium`) submitted privately via GitHub Security Advisories on `telegraphprotocol/telegraph-contracts` per `SECURITY.md` (zero public leakage).
5. **Telegraph MCP Escrow Evidence (`7` distinct UTC dates, including official Claude Code Integrations-page client)**:
   - Audits redacted `@telegraphprotocol/telegraph-protocol-mcp@latest` transcripts across **`2026-12-20`, `12-21`, `12-22`, `12-24`, `12-27`, `12-29`, and `12-31 UTC` (Claude Code `v2.1.354`)** for secret hygiene (`CLEAN`).

---

## 2. Runtime & Cost Profile

| Component | Runtime Host | Operational Cost | Typical Latency | Safeguards |
| --- | --- | --- | --- | --- |
| Track 01 Miners (`138` edge routes) | Cloudflare Workers + free LLM failover | `$0/mo` (free tiers + public APIs) | `80–650 ms` | Parallel failover, 30s isolate cache, `UNVERIFIED` / HTTP `400` input guards, `$0.01` test USDC floor |
| Track 02 Evaluator Serving (`480` adapters) | Oracle Cloud Phoenix ARM64 (`systemd`) via `https://t2.sidecoo.com` | `$0/mo` (Always Free ARM64 + Named Tunnel) | `2.9–5.3 s` warm batch | Deterministic ABI 4 `foundation_engine.wasm` (`95436331...`, `0-ULP`), 4 MiB cap, max 256 pairs/request, HTTP 200 chunked keepalive |
| Track 03 Eval Pool Pipeline | Local Python + Phoenix hourly `telegraph-t3-sync.timer` | `$0` (public APIs + Sepolia testnet) | 50-row sync batches | Offline provenance, `50/50` length parity, `0%` `chosen == truth`, Jaccard dedup, `0%` Track 02 overlap |

---

## 3. MCP Wallet-Escrow Reconciliation (`7` Distinct UTC Dates)

| UTC Date | Client & Transcript | Calls | Escrow Floor | Secret Check |
| --- | --- | --- | --- | --- |
| `2026-12-20` | [`mcp-evidence/2026-12-20-utc-mcp-wallet.json`](mcp-evidence/2026-12-20-utc-mcp-wallet.json) | `9/9 PASS` (discovery + 5 paid `telegraph_ask` + account check) | `$0.01` test USDC | `CLEAN` |
| `2026-12-21` | [`mcp-evidence/2026-12-21-utc-mcp-wallet.json`](mcp-evidence/2026-12-21-utc-mcp-wallet.json) | `9/9 PASS` (3 ranked `telegraph_ask` + 3 direct `telegraph_ask_miner`) | `$0.01` test USDC | `CLEAN` |
| `2026-12-22` | [`mcp-evidence/2026-12-22-utc-mcp-wallet.json`](mcp-evidence/2026-12-22-utc-mcp-wallet.json) | `9/9 PASS` (`v2.4.4`, 3 ranked + 3 direct calls) | `$0.01` test USDC | `CLEAN` |
| `2026-12-24` | [`mcp-evidence/2026-12-24-utc-mcp-wallet.json`](mcp-evidence/2026-12-24-utc-mcp-wallet.json) | `8/9 PASS` (`v2.4.4`, ranked + direct calls on `air-quality` & `chem-pubchem`) | `$0.01` test USDC | `CLEAN` |
| `2026-12-27` | [`mcp-evidence/2026-12-27-utc-mcp-wallet.json`](mcp-evidence/2026-12-27-utc-mcp-wallet.json) | `8/9 PASS` (`v2.4.4`, live fleet discovery, ranked + direct Omni router `#7158` / `#7159`) | `$0.01` test USDC | `CLEAN` |
| `2026-12-29` | [`mcp-evidence/2026-12-29-utc-mcp-wallet.json`](mcp-evidence/2026-12-29-utc-mcp-wallet.json) | `9/9 PASS` (`v2.4.4`, 3 ranked `telegraph_ask` + 3 direct `telegraph_ask_miner` + balance check) | `$0.01` test USDC | `CLEAN` |
| `2026-12-31` | **Claude Code (`v2.1.354`)** · [`mcp-evidence/2026-12-31-utc-claude-code-mcp.json`](mcp-evidence/2026-12-31-utc-claude-code-mcp.json) | **`6/6 PASS`** (official Integrations-page client: `telegraph_account` before/after, `telegraph_find_miners` `124` active, ranked `telegraph_ask` `CRYPTO_PRICE_USD` & `FX_NOW_EUR`, direct `telegraph_ask_miner` `bc-s2p2-stock-yahoo`) | `$0.01` test USDC | `CLEAN` |
