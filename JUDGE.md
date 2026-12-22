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
1. **Track 01 (Live Edge Miners & On-Chain Integrity)**:
   - Confirms Cloudflare Workers `/health` (`routes >= 67`, zero-key edge runtime).
   - Runs **unseen + adversarial + missing-parameter probes** (verifying exact HTTP `400` on missing inputs, truthful false/unverified claim rejection on fact-check routes, live SEC EDGAR XBRL, Open-Meteo AQ, NOAA/NWS alerts, deterministic base-10 purchase/invoice/contract math, and multi-RPC Ethereum queries).
   - Audits every registered miner on `devnode.telegraphprotocol.com/api/miners/{id}`: exact `yaml_hash` parity with pinned GitHub raw commits, zero disqualifications, and live `active / pending / rejected` status counts.
2. **Track 02 (Evaluator Adapters — Public Benchmark Proof + Bit-Exact Parity)**:
   - Recomputes full Ethereum Keccak-256 (`0x01` domain separator) of every `.safetensors` artifact and matches it against both local manifests and live `devnode.telegraphprotocol.com/api/wasm/{id}` `wasm_hash`.
   - Verifies live health of the permanent Cloudflare Named Tunnel (`https://t2.sidecoo.com/health`) running official `adapterexec` (`engine.wasm` + `foundation.json`).
   - Audits all Wave 5 public human-annotated benchmark reports (`track2/wave5/`): raw foundation vs adapter accuracy on blind Test-A (`>= 80%`, `delta >= +5%`, exact McNemar `p < 0.05`), OOD transfer Test-B (`delta > 0`), and general-domain Guard retention (`drop <= 2%`), with zero Track 03 reuse.
3. **Track 03 (Evaluation Pool Material — Full Catalog Coverage & Anti-Shortcut Audit)**:
   - Queries live `devnode.telegraphprotocol.com/api/evalpool/submissions/mine` for exact `eligible + admitted` count, distinct canonical intents (`137` — 100% of active catalog), and rejection rate.
   - Reports aggregate corpus anti-shortcut metrics (overlap balance, length balance, zero `chosen == truth`, template opening diversity) without exposing raw evaluation prompts publicly.
4. **End-to-End Telegraph MCP Escrow Proof (Multi-Day UTC)**:
   - Verifies redacted `@telegraphprotocol/mcp-server` transcripts across **3 distinct UTC dates** (`2026-12-20`, `2026-12-21`, `2026-12-22`), SHA-256 checksums, zero secret leaks, and on-chain Sepolia USDC escrow settlement.

---

## 2. Rubric Alignment Summary

| Track | Official Judging Focus | Delivered Engineering Evidence |
|---|---|---|
| **Track 01 — Miners** | Real authoritative data, uptime, accuracy, breadth across intents, honest failure handling | **67 distinct miners** on Cloudflare Workers edge (`0` paid API keys, multi-source failover, strict `400` on missing params, truthful `False`/`Unverified` claim handling, full `reason_field: answer` + `output_schema` across the entire judgment fleet, live on-chain Sepolia registrations). |
| **Track 02 — Evaluator Adapters** | Real evaluation gain on target domain, determinism (`adapterexec`), zero leakage, generalization | **Wave 5 open-licensed human-annotated public benchmarks** (`BLiMP`, `VitaminC`, `RAID`, `FinQA`, `HumanEvalPack`) trained with `LoRA+ / LP-FT / BT+KL / WiSE-FT`, strictly gated on blind Test-A + OOD Test-B + Guard + exact McNemar `p < 0.05`, served deterministically via permanent Named Tunnel `https://t2.sidecoo.com/run/wave5_<FAMILY>`. |
| **Track 03 — Evaluation Pool** | Coverage across canonical intents, primary-source provenance, low rejection rate, anti-shortcut quality | **100% canonical intent coverage (`137` distinct intents)** combining live primary-source API ground truth (CISA KEV, OpenAlex, ClinicalTrials.gov, Federal Register, World Bank, DeFiLlama, PubChem, Open-Meteo), exact deterministic verification suites, keyless `truth_source` YAMLs, and overlap-inverted / length-balanced waves. |
| **Operational Proof & Transparency** | Reproducibility, real MCP usage, honest disclosure | One-command `verify.py --judge`, 3-day UTC `@telegraphprotocol/mcp-server` escrow transcripts, [INTEGRITY.md](./INTEGRITY.md) change log, and reproducible per-adapter model cards. |

---

## 3. Cost, Latency & Architecture Profile

| Component | Runtime Host | Operational Cost | Typical Latency | Reliability & Safety |
|---|---|---|---|---|
| 67 Track 01 Miners | Cloudflare Workers Edge | $0/mo (Workers free tier + public APIs) | 80–450 ms | Multi-upstream failover, 30–300s isolate cache, strict input validation (`400`/`404`, never fabricated `200`). |
| Track 02 Wave 5 Inference | WSL2 `adapterexec` behind `https://t2.sidecoo.com` | $0/mo (Cloudflare Named Tunnel) | ~180–650 ms/batch | Deterministic `engine.wasm`, 4 MiB body cap, max 256 pairs/request, chunked transfer supported, zero key exposure. |
| Track 03 Eval Pool Pipeline | Local Python + Foundry `cast` EIP-191 signer | $0 (public APIs + Sepolia testnet) | Batch gated | Offline `evalpool-quality-v2` validator + Jaccard dedup + shortcut audit gate prior to every signed upload. |

---

## 4. Multi-Day MCP Delivery-to-Escrow Reconciliation

| UTC Date | Transcript Artifact | Queries Executed | Escrow Floor | Secret-Leak Audit |
|---|---|---|---|---|
| `2026-12-20` | [`mcp-evidence/2026-12-20-utc-mcp-wallet.json`](./mcp-evidence/2026-12-20-utc-mcp-wallet.json) | Live discovery + paid `telegraph_ask_miner` calls | `$0.01` Sepolia testUSDC/query | `CLEAN` |
| `2026-12-21` | [`mcp-evidence/2026-12-21-utc-mcp-wallet.json`](./mcp-evidence/2026-12-21-utc-mcp-wallet.json) | Cross-intent Day-2 escrow calls | `$0.01` Sepolia testUSDC/query | `CLEAN` |
| `2026-12-22` | [`mcp-evidence/2026-12-22-utc-mcp-wallet.json`](./mcp-evidence/2026-12-22-utc-mcp-wallet.json) | Day-3 multi-miner escrow verification | `$0.01` Sepolia testUSDC/query | `CLEAN` |

---

## 5. Known Scope & Active Status Notes

- **Track 02 On-Chain Queue**: Track 02 adapters registered after seed epoch `237` are indexed on `devnode` as `pending (awaiting_seed_epoch)` pending the next scheduled evaluator seed epoch. All Wave 5 adapters include full offline reproducible benchmark proofs (`Test-A`, `Test-B`, `Guard`, exact McNemar `p`-values) and live `adapterexec` verification via `https://t2.sidecoo.com`.
- **Track 03 Prompt Privacy**: In keeping with evaluation pool hygiene, raw `preference_pair` prompts are never published in this repository; `track3/PROVENANCE.md` and `track3/inventory.json` publish aggregate counts, SHA-256 row hashes, primary-source domains, and shortcut audit summaries.
- **Full Audit Log**: See [INTEGRITY.md](./INTEGRITY.md) for the complete factual disclosure of every upgrade and retraction across Waves 1–7.
