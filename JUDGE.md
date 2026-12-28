# Judge Verification Guide — Telegraph Protocol Season II · Part 2

**Builder**: `boowenchen` (Discord `bowen0715`) · **Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B` · **Network**: Ethereum Sepolia (`11155111`) · **Diamond**: `0x72a70e949362670Bf8bceAd24eFC5b8f950aa08b`

---

## 1. Three-Minute Verification (`python3 verify.py --judge`)

```bash
git clone https://github.com/boowenchen/telegraph-s2p2.git
cd telegraph-s2p2
python3 verify.py --judge
```

Zero pip installs and zero API keys required. The script performs fail-closed live checks across all three tracks:

1. **Track 01 — Miners (`88` Anjoman-submitted miners: `73` active + `15` pending `#7374, #7408–#7421`, `0` rejected)**:
   - Checks Cloudflare Workers `/health` (`routes = 168`, `89/89` core HTTP 200 smoke checks + `79` multi-intent endpoints) and runs 26 deep live probes covering anti-fabrication (`UNVERIFIED` when required facts are omitted), OFAC SDN + Chainalysis + UN sanctions screening, NVD + OSV/GHSA + FIRST EPSS + CISA KEV CVE triage, SEC XBRL, Open-Meteo AQI, NOAA alerts, ASX live equities, GLEIF corporate registry, Feodo IP threat intel, code-patch verification, live 384-d embeddings (`@cf/baai/bge-small-en-v1.5`), and strict HTTP `400` validation.
   - Verifies live on-chain registration status, zero disqualifications, and SHA-256 `yaml_hash` parity on `devnode.telegraphprotocol.com/api/miners/{id}` across the entire fleet, including all `14` new 2-intent micro-routers (`bc-s2p2-micro-01..14`, `#7408–#7421`, `28` live smoke-tested intents).
   - Model disclosure: Evidence-grounded synthesis/review routes and eval routers invoke Cloudflare Workers AI free-tier models (`@cf/meta/llama-3.1-8b-instruct-fast` with two-attempt retry and automatic `@cf/meta/llama-3.2-3b-instruct` failover, plus `@cf/baai/bge-small-en-v1.5` for embeddings) with deterministic fallback.
2. **Track 02 — Evaluator Adapters (`1` active Champion + `65` pending challengers; `66/66` submitted on Anjoman, `0` rejected)**:
   - Confirms live on-chain Champion `#1825 IMAGE_CAPTIONING` (`22/27 = 81.48%`; permanent mirror at `https://t2.sidecoo.com/run/IMAGE_CAPTIONING`) and 65 pending challengers served from `https://t2.sidecoo.com`, anchored by **`28` flagship `v6_natural` Dual-Regime adapters (`#2229, #2235, #2258–#2283`, Dual-LR + SVD-LoRA Souping + 4-pt WiSE-FT, `+13.5%` to `+60.8%` untouched OOD no-ref gain, `100.0%` with-ref, `guard_drop <= 1`, `8/8` live Go/ONNX parity checks verified)** alongside `9` Wave 5/`wave5r2`, `9` Hard-Domain, and `19` Permanent-Endpoint challengers.
   - Recomputes Ethereum Keccak-256 (`0x01` domain separator) for every local `.safetensors` file and matches against both manifests and live on-chain `wasm_hash`.
   - Prints full `adapters/v6_natural/GATE_REPORT_V6_NATURAL_ALL.json` and `adapters/wave5/*.wave5.json` gate summaries and verifies live health of `https://t2.sidecoo.com/health` (`adapterexec` deterministic runtime, 32-slot concurrency).
3. **Track 03 — Evaluation Pool (`4,707+` live eligible/admitted rows across `142/142` canonical intents — only 100% catalog coverage on devnode; `4,706` submitted on Anjoman)**:
   - Paginates live `devnode.telegraphprotocol.com/api/evalpool/submissions/mine` to confirm active row counts and 100% intent coverage (`+51` intents ahead of #1 volume pool; `4,205` curated primary set; `2,106` anti-shortcut core including Wave 11 Goldilocks v5 `25/25`-balanced `material_check`-complete rows in [`track3/CURATED-CLAIM.md`](track3/CURATED-CLAIM.md)).
4. **Telegraph MCP Escrow Evidence (`5` distinct UTC dates)**:
   - Audits redacted `@telegraphprotocol/telegraph-protocol-mcp@latest` (`v2.4.4`) wallet-escrow transcripts (`2026-12-20`, `2026-12-21`, `2026-12-22`, `2026-12-24`, `2026-12-27 UTC`) for secret hygiene (`CLEAN`).

---

## 2. Runtime & Cost Profile

| Component | Runtime Host | Operational Cost | Typical Latency | Safeguards |
| --- | --- | --- | --- | --- |
| Track 01 Miners (`168` edge routes) | Cloudflare Workers + Workers AI dual-model failover | `$0/mo` (Workers free tier + public APIs) | `80–650 ms` | Parallel failover, 30s isolate cache, `UNVERIFIED` / HTTP `400` input guards, `$0.01` test USDC floor |
| Track 02 Evaluator Serving (`90+` adapters) | WSL2 `adapterexec` via `https://t2.sidecoo.com` | `$0/mo` (Cloudflare Named Tunnel) | `2.9–5.3 s` warm batch | Deterministic `engine.wasm`, 4 MiB body cap, max 256 pairs/request, HTTP 200 chunked keepalive |
| Track 03 Eval Pool Pipeline | Local Python + Foundry `cast` EIP-191 signer | `$0` (public standards + Sepolia testnet) | 16-row / 50-row sync batches | Offline provenance, 25/25 class balance, `material_check` completeness, Jaccard dedup, 0% Track 02 overlap |

---

## 3. MCP Wallet-Escrow Reconciliation

| UTC Date | Transcript | Calls | Escrow Floor | Secret Check |
| --- | --- | --- | --- | --- |
| `2026-12-20` | [`mcp-evidence/2026-12-20-utc-mcp-wallet.json`](mcp-evidence/2026-12-20-utc-mcp-wallet.json) | 9/9 PASS (discovery + 5 paid `telegraph_ask` + account check) | `$0.01` test USDC | `CLEAN` |
| `2026-12-21` | [`mcp-evidence/2026-12-21-utc-mcp-wallet.json`](mcp-evidence/2026-12-21-utc-mcp-wallet.json) | 9/9 PASS (3 ranked `telegraph_ask` + 3 direct `telegraph_ask_miner`) | `$0.01` test USDC | `CLEAN` |
| `2026-12-22` | [`mcp-evidence/2026-12-22-utc-mcp-wallet.json`](mcp-evidence/2026-12-22-utc-mcp-wallet.json) | 9/9 PASS (`v2.4.4`, 3 ranked + 3 direct calls) | `$0.01` test USDC | `CLEAN` |
| `2026-12-24` | [`mcp-evidence/2026-12-24-utc-mcp-wallet.json`](mcp-evidence/2026-12-24-utc-mcp-wallet.json) | 8/9 PASS (`v2.4.4`, ranked + direct calls on `air-quality` & `chem-pubchem`) | `$0.01` test USDC | `CLEAN` |
| `2026-12-27` | [`mcp-evidence/2026-12-27-utc-mcp-wallet.json`](mcp-evidence/2026-12-27-utc-mcp-wallet.json) | 8/9 PASS (`v2.4.4`, 73-miner discovery, ranked + direct Omni router `#7158` / `#7159` calls) | `$0.01` test USDC | `CLEAN` |
