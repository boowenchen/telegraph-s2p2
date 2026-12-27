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

1. **Track 01 — Miners (`82` registered miners: `73` active + `9` Omni expansion routers `#7372–#7377, #7381–#7383`, `0` rejected; `137/137` (100%) canonical on-chain intents covered)**:
   - Checks Cloudflare Workers `/health` (`routes = 160+`, `89/89` core HTTP 200 smoke checks + `79` Omni endpoints) and runs 26 deep live probes including anti-fabrication checks (returning `UNVERIFIED` when required facts are omitted), OFAC SDN + Chainalysis + UN sanctions screening, NVD + OSV/GHSA + FIRST EPSS + CISA KEV CVE triage, SEC XBRL, Open-Meteo AQI, NOAA alerts, ASX live equities, GLEIF corporate registry, Feodo IP threat intel, code-patch verification, live 384-d embeddings (`@cf/baai/bge-small-en-v1.5`), and strict HTTP `400` validation.
   - Verifies live on-chain registration status and SHA-256 `yaml_hash` parity on `devnode.telegraphprotocol.com/api/miners/{id}`.
   - Model disclosure: Evidence-grounded synthesis/review routes and Omni eval routers invoke Cloudflare Workers AI free-tier models (`@cf/meta/llama-3.1-8b-instruct-fast` with automatic `@cf/meta/llama-3.2-3b-instruct` failover, plus `@cf/baai/bge-small-en-v1.5` for embeddings) with deterministic fallback.
2. **Track 02 — Evaluator Adapters (`1` active Champion + `31` pending challengers; `32` active/pending families)**:
   - Confirms live on-chain Champion `#1825 IMAGE_CAPTIONING` (`22/27 = 81.48%`; permanent mirror of identical artifact at `https://t2.sidecoo.com/run/IMAGE_CAPTIONING`) and 31 pending challengers served from `https://t2.sidecoo.com` (`#2072–#2090`, `#2093–#2094`, `#2102`, `#2122`, `#2131`, `#2134–#2137`, `#2175`, `#2213–#2214`).
   - Recomputes Ethereum Keccak-256 (`0x01` domain separator) for local `.safetensors` files and matches them against manifests and live on-chain `wasm_hash`.
   - Verifies live health of `https://t2.sidecoo.com/health` (`adapterexec` deterministic runtime, 32-slot concurrency).
3. **Track 03 — Evaluation Pool (`4,660` live eligible/admitted rows across `142/142` intents — only 100% catalog coverage on devnode; `4,660/4,660` submitted on Anjoman)**:
   - Paginates live `devnode.telegraphprotocol.com/api/evalpool/submissions/mine` to confirm active row counts and 100% intent coverage (`+51` intents ahead of #1 volume pool; `4,158` curated primary set; `2,059` anti-shortcut core in [`track3/CURATED-CLAIM.md`](track3/CURATED-CLAIM.md)).
4. **Telegraph MCP Escrow Evidence (`5` distinct UTC dates)**:
   - Audits redacted `@telegraphprotocol/telegraph-protocol-mcp@latest` (`v2.4.4`) wallet-escrow transcripts (`2026-12-20`, `2026-12-21`, `2026-12-22`, `2026-12-24`, `2026-12-27 UTC`) for secret hygiene (`CLEAN`).

---

## 2. Runtime & Cost Profile

| Component | Runtime Host | Operational Cost | Typical Latency | Safeguards |
| --- | --- | --- | --- | --- |
| Track 01 Miners (`138` edge routes) | Cloudflare Workers + Workers AI dual-model failover | `$0/mo` (Workers free tier + public APIs) | `80–650 ms` | Parallel failover, 30s isolate cache, `UNVERIFIED` / HTTP `400` input guards, `$0.01` test USDC floor |
| Track 02 Evaluator Serving | WSL2 `adapterexec` via `https://t2.sidecoo.com` | `$0/mo` (Cloudflare Named Tunnel) | `2.9–5.3 s` warm batch | Deterministic `engine.wasm`, 4 MiB body cap, max 256 pairs/request, HTTP 200 chunked keepalive |
| Track 03 Eval Pool Pipeline | Local Python + Foundry `cast` EIP-191 signer | `$0` (public standards + Sepolia testnet) | 16-row sync batches | Offline provenance, length-balance, Jaccard dedup, and cross-track overlap checks |

---

## 3. MCP Wallet-Escrow Reconciliation

| UTC Date | Transcript | Calls | Escrow Floor | Secret Check |
| --- | --- | --- | --- | --- |
| `2026-12-20` | [`mcp-evidence/2026-12-20-utc-mcp-wallet.json`](mcp-evidence/2026-12-20-utc-mcp-wallet.json) | 9/9 PASS (discovery + 5 paid `telegraph_ask` + account check) | `$0.01` test USDC | `CLEAN` |
| `2026-12-21` | [`mcp-evidence/2026-12-21-utc-mcp-wallet.json`](mcp-evidence/2026-12-21-utc-mcp-wallet.json) | 9/9 PASS (3 ranked `telegraph_ask` + 3 direct `telegraph_ask_miner`) | `$0.01` test USDC | `CLEAN` |
| `2026-12-22` | [`mcp-evidence/2026-12-22-utc-mcp-wallet.json`](mcp-evidence/2026-12-22-utc-mcp-wallet.json) | 9/9 PASS (`v2.4.4`, 3 ranked + 3 direct calls) | `$0.01` test USDC | `CLEAN` |
| `2026-12-24` | [`mcp-evidence/2026-12-24-utc-mcp-wallet.json`](mcp-evidence/2026-12-24-utc-mcp-wallet.json) | 8/9 PASS (`v2.4.4`, ranked + direct calls on `air-quality` & `chem-pubchem`) | `$0.01` test USDC | `CLEAN` |
| `2026-12-27` | [`mcp-evidence/2026-12-27-utc-mcp-wallet.json`](mcp-evidence/2026-12-27-utc-mcp-wallet.json) | 8/9 PASS (`v2.4.4`, 73-miner discovery, ranked + direct Omni router `#7158` / `#7159` calls) | `$0.01` test USDC | `CLEAN` |
