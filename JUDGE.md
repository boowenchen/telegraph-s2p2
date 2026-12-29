# Judge Verification Guide — Telegraph Protocol Season II · Part 2

**Builder**: `boowenchen` (Discord `bowen0715`) · **Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B` · **Network**: Ethereum Sepolia (`11155111`) · **Diamond**: `0x72a70e949362670Bf8bceAd24eFC5b8f950aa08b`

---

## 1. One-Command Verification (`python3 verify.py --judge`)

```bash
git clone https://github.com/boowenchen/telegraph-s2p2.git
cd telegraph-s2p2
python3 verify.py --judge
```

Zero pip installs and zero API keys required. The script performs fail-closed live checks across all three tracks:

1. **Track 01 — Miners (`110` active miners across `125` canonical intents · `116` Anjoman `MINER` entries)**:
   - Checks Cloudflare Workers `/health` (`routes = 138`, `89/89` core HTTP 200 smoke checks) and runs 26 live probes covering anti-fabrication (`UNVERIFIED` when order/tracking/SKU/PO facts are omitted), OFAC SDN + Chainalysis + UN sanctions screening, NVD + OSV/GHSA + FIRST EPSS + CISA KEV CVE triage, SEC XBRL, Open-Meteo AQI, NOAA alerts, ASX live equities, GLEIF corporate registry, Feodo IP threat intel, code-patch verification, and strict HTTP `400` validation.
   - Verifies live on-chain registration status, zero disqualifications, and SHA-256 `yaml_hash` parity on `devnode.telegraphprotocol.com/api/miners/{id}` across the entire fleet.
   - Model disclosure (`$0` free-tier stack): Routes requiring synthesis or verification use a 4-tier free-tier failover chain — Google AI Studio (`gemini-3.1-flash-lite` -> `gemini-3.5-flash-lite`, `thinkingBudget: 0`), Groq (`openai/gpt-oss-120b`), OpenRouter (`google/gemma-4`), and Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fast` -> `@cf/meta/llama-3.2-3b-instruct`, plus `@cf/baai/bge-small-en-v1.5` for 384-d embeddings) — with deterministic rule-based fallback.
2. **Track 02 — Evaluator Adapters (`5` active Champions + `62` pending challengers · `93+` Anjoman `WASM` entries)**:
   - Confirms live on-chain Champions **`#1825 IMAGE_CAPTIONING` (`81.48%`)**, **`#1955 FACT_CHECK` (`96.67%`, VitaminC `CC BY-SA 3.0`)**, **`#2089 CRYPTO_TRANSFER_VERIFY` (`88.46%`)**, **`#2122 URL_SCAN` (`66.67%`)**, and **`#2131 GAME_RESULT` (`100.00%`)**, plus `62` pending challengers anchored by **`56` `v6_natural` LoRA-v2 adapters (`#2229–#2345`)**.
   - Recomputes Ethereum Keccak-256 (`0x01` domain separator) for every local `.safetensors` file and matches against both `adapters/registered-adapters.json` and live on-chain `wasm_hash` (`0` mismatches).
   - Verifies live health of `https://t2.sidecoo.com/health` (Oracle Cloud Phoenix ARM64 `adapterexec` ABI 4 runtime, `foundation_engine.wasm` SHA-256 `95436331...`) and prints `adapters/v6_natural/GATE_REPORT_V6_NATURAL_ALL.json` (`58 PASS_SHIP / 67 evaluated`) and `adapters/wave5/*.wave5.json` gate summaries; blind-OOD audit records for Waves 8–9 live in `adapters/v6_natural/OOD_AUDIT_REPORT.json`.
3. **Track 03 — Evaluation Pool (`10,638` live eligible/admitted rows across `142/142` canonical intents · `10,605+` Anjoman `EVAL` entries)**:
   - Paginates live `devnode.telegraphprotocol.com/api/evalpool/submissions/mine` to verify active row count, `4.20%` lifetime reject rate, and `142/142` (`100%`) canonical intent coverage (`10,136` curated primary rows across Waves 4–14b in [`track3/CURATED-CLAIM.md`](track3/CURATED-CLAIM.md); `0` raw text published).
4. **Telegraph MCP Escrow Evidence (`6` distinct UTC dates)**:
   - Audits redacted `@telegraphprotocol/telegraph-protocol-mcp@latest` (`v2.4.4`) wallet-escrow transcripts (`2026-12-20`, `2026-12-21`, `2026-12-22`, `2026-12-24`, `2026-12-27`, `2026-12-29 UTC`) for secret hygiene (`CLEAN`).

---

## 2. Runtime & Cost Profile

| Component | Runtime Host | Operational Cost | Typical Latency | Safeguards |
| --- | --- | --- | --- | --- |
| Track 01 Miners (`138` edge routes) | Cloudflare Workers + 4-tier free LLM failover | `$0/mo` (free tiers + public APIs) | `80–650 ms` | Parallel failover, 30s isolate cache, `UNVERIFIED` / HTTP `400` input guards, `$0.01` test USDC floor |
| Track 02 Evaluator Serving (`90+` adapters) | Oracle Cloud Phoenix ARM64 (`systemd`) via `https://t2.sidecoo.com` | `$0/mo` (Always Free ARM64 + Named Tunnel) | `2.9–5.3 s` warm batch | Deterministic ABI 4 `foundation_engine.wasm` (`95436331...`, `0-ULP`), 4 MiB cap, max 256 pairs/request, HTTP 200 chunked keepalive |
| Track 03 Eval Pool Pipeline | Local Python + Phoenix hourly `telegraph-t3-sync.timer` | `$0` (public APIs + Sepolia testnet) | 50-row sync batches | Offline provenance, `50/50` length parity, `0%` `chosen == truth`, Jaccard dedup, `0%` Track 02 overlap |

---

## 3. MCP Wallet-Escrow Reconciliation (`6` Distinct UTC Dates)

| UTC Date | Transcript | Calls | Escrow Floor | Secret Check |
| --- | --- | --- | --- | --- |
| `2026-12-20` | [`mcp-evidence/2026-12-20-utc-mcp-wallet.json`](mcp-evidence/2026-12-20-utc-mcp-wallet.json) | `9/9 PASS` (discovery + 5 paid `telegraph_ask` + account check) | `$0.01` test USDC | `CLEAN` |
| `2026-12-21` | [`mcp-evidence/2026-12-21-utc-mcp-wallet.json`](mcp-evidence/2026-12-21-utc-mcp-wallet.json) | `9/9 PASS` (3 ranked `telegraph_ask` + 3 direct `telegraph_ask_miner`) | `$0.01` test USDC | `CLEAN` |
| `2026-12-22` | [`mcp-evidence/2026-12-22-utc-mcp-wallet.json`](mcp-evidence/2026-12-22-utc-mcp-wallet.json) | `9/9 PASS` (`v2.4.4`, 3 ranked + 3 direct calls) | `$0.01` test USDC | `CLEAN` |
| `2026-12-24` | [`mcp-evidence/2026-12-24-utc-mcp-wallet.json`](mcp-evidence/2026-12-24-utc-mcp-wallet.json) | `8/9 PASS` (`v2.4.4`, ranked + direct calls on `air-quality` & `chem-pubchem`) | `$0.01` test USDC | `CLEAN` |
| `2026-12-27` | [`mcp-evidence/2026-12-27-utc-mcp-wallet.json`](mcp-evidence/2026-12-27-utc-mcp-wallet.json) | `8/9 PASS` (`v2.4.4`, live fleet discovery, ranked + direct Omni router `#7158` / `#7159`) | `$0.01` test USDC | `CLEAN` |
| `2026-12-29` | [`mcp-evidence/2026-12-29-utc-mcp-wallet.json`](mcp-evidence/2026-12-29-utc-mcp-wallet.json) | `9/9 PASS` (`v2.4.4`, 3 ranked `telegraph_ask` + 3 direct `telegraph_ask_miner` + balance check) | `$0.01` test USDC | `CLEAN` |
