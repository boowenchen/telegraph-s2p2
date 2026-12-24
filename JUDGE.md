# Judge Evaluation Guide — Telegraph Protocol Season II · Part 2

**Builder**: `boowenchen` · **Wallet**: `0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B` · **Chain**: Ethereum Sepolia (`11155111`) · **Diamond**: `0x72a70e949362670Bf8bceAd24eFC5b8f950aa08b`

This one-page guide maps every verifiable artifact directly to the Season II Part 2 judging rubric so any judge can audit all three tracks in under three minutes with zero API keys or private keys.

---

## 1. Three-Minute Live Verification (`python3 verify.py --judge`)

```bash
git clone https://github.com/boowenchen/telegraph-s2p2.git
cd telegraph-s2p2
python3 verify.py --judge
```

What `--judge` verifies live (fail-closed, zero dependencies beyond Python 3 stdlib):
1. **Track 01 (89 On-Chain Miners · 84 Active Anjoman Submissions · 5 Zero-Source Shells Withdrawn)**:
   - Confirms Cloudflare Workers `/health` (`routes = 88`, `89/89` smoke PASS) and **14/14 adversarial anti-fabrication probes** (bare tracking/SKU/return/telemetry/booking queries strictly return `UNVERIFIED` with `confidence <= 0.25`; myth fact-checks never confirm on token overlap).
   - Discloses Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fast`, free tier) used strictly for evidence-grounded synthesis on 4 judgment routes (`/m/wiki-factcheck`, `/m/biomed-pubmed`, `/m/epmc-synthesis`, `/m/code-review`) with deterministic fallback.
   - Audits all registered miners on `devnode.telegraphprotocol.com/api/miners/{id}` (`63 active / 16 pending / 10 rejected` live snapshot; 15 miners updated on-chain to fix official scoring fields & natural-language params; 5 zero-source shells withdrawn from Anjoman).
2. **Track 02 (Live On-Chain Champion `#1825` + 24 Active Permanent-Endpoint Challengers on `t2.sidecoo.com`)**:
   - Verifies live on-chain **Champion `#1825 IMAGE_CAPTIONING`** (`22/27 = 81.48%`; original quick-tunnel URL expired — live permanent mirror at `https://t2.sidecoo.com/run/IMAGE_CAPTIONING`) plus 24 active pending challengers on `https://t2.sidecoo.com` (`#1955, #1958, #1966, #1972, #1973`, `#2072–#2090`). Honestly discloses withdrawals of `#1940` (rejected `0/15`) and `#1978` (`1/10` on natural-format probe).
   - Recomputes full Ethereum Keccak-256 (`0x01` domain separator) of every `.safetensors` artifact and matches it against local manifests and live on-chain `wasm_hash`.
   - Verifies live health of the permanent Cloudflare Named Tunnel (`https://t2.sidecoo.com/health`) running official `adapterexec`.
3. **Track 03 (`4,649` Live `eligible` · `4,147` Self-Audited Primary Claim Across `137` Intents)**:
   - Queries live `devnode.telegraphprotocol.com/api/evalpool/submissions/mine` confirming **`4,649` live `eligible` rows** across `137` intents (`1,975` quarantine, `414` rejected, `5` submitted intents currently at `0` eligible rows).
   - Publishes our **Self-Audited Curated Claim** ([`track3/CURATED-CLAIM.md`](track3/CURATED-CLAIM.md): **`4,147` claimed `eligible` rows**, proactively excluding `502` legacy Wave 1–3 length-skewed rows, plus Wave 9's actual `58 eligible / 120 quarantine / 14 rejected` breakdown and bimodal `ref-overlap` regime transparency).
4. **End-to-End Telegraph MCP Escrow Proof (4 Distinct UTC Dates)**:
   - Verifies redacted `@telegraphprotocol/telegraph-protocol-mcp@latest` (`v2.4.4`) wallet-escrow transcripts across `2026-12-20`, `2026-12-21`, `2026-12-22`, and `2026-12-24 UTC` (`CLEAN` secret-leak check).

---

## 2. Rubric Alignment Summary

| Track | Official Judging Focus | Delivered Engineering Evidence |
|---|---|---|
| **Track 01 — Miners** | Authoritative data, uptime, accuracy, breadth, honest failure handling | **84 active Anjoman submissions** (`89` on-chain `#6597–#7114`, `5` zero-source shells withdrawn; `89/89` smoke PASS + `14/14` anti-fabrication probes PASS; 15 YAMLs fixed on-chain for official scoring fields; Workers AI disclosed on 4 evidence-grounded judgment routes). |
| **Track 02 — Evaluator Adapters** | Real evaluation gain, determinism (`adapterexec`), zero leakage, generalization | **Live On-Chain Champion `#1825 IMAGE_CAPTIONING` (`81.48%`; permanent mirror `t2.sidecoo.com/run/IMAGE_CAPTIONING`)** + **24 active pending challengers on `https://t2.sidecoo.com`** (`#1955, #1958, #1966, #1972, #1973`, `#2072–#2090`). `#1940` (rejected `0/15`) and `#1978` (`1/10` audit) honestly withdrawn. |
| **Track 03 — Evaluation Pool** | Catalog coverage, primary-source provenance, low rejection rate, anti-shortcut quality | **`4,649` live `eligible` rows across `137` intents** (`5` submitted intents at `0` eligible not claimed); **Self-Audited Primary Claim: `4,147` rows** (`2,048` strict anti-shortcut Waves 7–9 core, Wave 9 `14` rejections disclosed, bimodal `ref-overlap` disclosed, `0` raw leaks: [`track3/CURATED-CLAIM.md`](track3/CURATED-CLAIM.md)). |
| **Operational Proof & Transparency** | Reproducibility, real MCP usage, honest disclosure | One-command `verify.py --judge`, 4-day UTC MCP v2.4.4 escrow transcripts, [`v2.0-demo`](DEMO.md), per-adapter Model Cards, and [`INTEGRITY.md`](INTEGRITY.md). |

---

## 3. Cost, Latency & Architecture Profile

| Component | Runtime Host | Operational Cost | Typical Latency | Reliability & Safety |
|---|---|---|---|---|
| 84 Active Track 01 Miners (88 routes) | Cloudflare Workers Edge + Workers AI (4 routes) | `$0/mo` (Workers free tier + 10k neurons/day free AI + public APIs) | `80–650 ms` | Parallel `Promise.any` failover, 30s isolate cache, strict `400` / `UNVERIFIED` anti-fabrication guard, `$0.01` test USDC floor. |
| Track 02 Wave 5 Inference | WSL2 `adapterexec` behind `https://t2.sidecoo.com` | `$0/mo` (Cloudflare Named Tunnel) | `2.9–5.3 s` warm batch | Deterministic `engine.wasm`, 4 MiB body cap, max 256 pairs/request, HTTP 200 chunked keepalive, zero key exposure. |
| Track 03 Eval Pool Pipeline | Local Python + Foundry `cast` EIP-191 signer | `$0` (public APIs + Sepolia testnet) | 16-row sync batches | Offline `evalpool-quality-v2` + Jaccard dedup + overlap-inversion audit prior to every signed upload. |

---

## 4. Multi-Day MCP Delivery-to-Escrow Reconciliation

| UTC Date | Transcript Artifact | Queries Executed | Escrow Floor | Secret-Leak Audit |
|---|---|---|---|---|
| `2026-12-20` | [`mcp-evidence/2026-12-20-utc-mcp-wallet.json`](./mcp-evidence/2026-12-20-utc-mcp-wallet.json) | 9/9 PASS (discovery + 5 paid `telegraph_ask` + account reconciliation) | `$0.01` Sepolia testUSDC | `CLEAN` |
| `2026-12-21` | [`mcp-evidence/2026-12-21-utc-mcp-wallet.json`](./mcp-evidence/2026-12-21-utc-mcp-wallet.json) | 9/9 PASS (3 ranked `telegraph_ask` + 3 direct `telegraph_ask_miner`) | `$0.01` Sepolia testUSDC | `CLEAN` |
| `2026-12-22` | [`mcp-evidence/2026-12-22-utc-mcp-wallet.json`](./mcp-evidence/2026-12-22-utc-mcp-wallet.json) | 9/9 PASS (`v2.4.4`, 3 ranked + 3 direct Wave 2/3 miner calls) | `$0.01` Sepolia testUSDC | `CLEAN` |
| `2026-12-24` | [`mcp-evidence/2026-12-24-utc-mcp-wallet.json`](./mcp-evidence/2026-12-24-utc-mcp-wallet.json) | 8/9 PASS (`v2.4.4`, live ranked + direct hits on upgraded Wave 4 miners `air-quality` & `chem-pubchem`) | `$0.01` Sepolia testUSDC | `CLEAN` |
