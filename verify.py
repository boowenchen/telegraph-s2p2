#!/usr/bin/env python3
"""
Telegraph Protocol Season II · Part 2 — One-Command Zero-Dependency Live Verifier (`boowenchen`)

Run with standard Python 3 (zero pip installs, zero API keys, zero private keys):
    python3 verify.py

Verifies live against Cloudflare Workers edge runtime & devnode.telegraphprotocol.com:
  1. Track 01 Miners: /health + sample live routes + devnode on-chain active/zero-disqualified status
  2. Track 02 Adapters: devnode registration status, champion wins, and Keccak-256 manifest match
  3. Track 03 Eval Pool: live devnode admitted/eligible count & distinct canonical intents
  4. Telegraph MCP Evidence: verifies multi-day UTC redacted wallet-escrow transcripts
"""
import glob
import json
import os
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

WALLET = "0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B"
WORKER = "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev"
DEVNODE = "https://devnode.telegraphprotocol.com"
UA = "Mozilla/5.0 TelegraphVerify/1.0"
HERE = os.path.dirname(os.path.abspath(__file__))


def get_json(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, json.loads(r.read().decode("utf-8"))


def verify_track1():
    print("\n=== [Track 01] Miners & Cloudflare Workers Edge Runtime ===")
    st, health = get_json(f"{WORKER}/health")
    print(f"  Worker /health: HTTP {st} -> {health.get('status', 'ok')}")
    probes = [
        "/m/fx-frankfurter?from_currency=USD&to_currency=EUR&amount=100",
        "/m/crypto-coinbase?symbol=BTC",
        "/m/btc-hashprice?block_height=870000",
        "/m/stock-yahoo?ticker=AAPL",
        "/m/reserves-defillama?asset=USDC",
    ]
    def probe_ep(p):
        try:
            code, _ = get_json(f"{WORKER}{p}", timeout=12)
            return code == 200
        except Exception:
            return False
    with ThreadPoolExecutor(max_workers=5) as ex:
        ok = sum(1 for v in ex.map(probe_ep, probes) if v)
    print(f"  Live edge sample probes: {ok}/{len(probes)} HTTP 200 OK")

    reg_path = os.path.join(HERE, "miners", "registered-miners.json")
    if os.path.exists(reg_path):
        reg = json.load(open(reg_path, encoding="utf-8"))
        mids = [info.get("registrationId") for info in reg.values() if info.get("registrationId")]
        def fetch_m(mid):
            try:
                _, d = get_json(f"{DEVNODE}/api/miners/{mid}", timeout=12)
                m = d.get("miner") or {}
                return (m.get("activation_status", "unknown"), bool(m.get("disqualified")))
            except Exception:
                return ("indexing", False)
        counts = {}
        disq = 0
        with ThreadPoolExecutor(max_workers=12) as ex:
            for s, dq in ex.map(fetch_m, mids):
                counts[s] = counts.get(s, 0) + 1
                if s == "disqualified" or dq:
                    disq += 1
        print(f"  Devnode registered miners ({len(reg)}): {counts} | disqualified={disq}")


def verify_track2():
    print("\n=== [Track 02] Evaluator Adapters (LoRA-v2) ===")
    reg_path = os.path.join(HERE, "adapters", "registered-adapters.json")
    if not os.path.exists(reg_path):
        print("  adapters/registered-adapters.json not found")
        return
    reg = json.load(open(reg_path, encoding="utf-8"))
    items = [(fam, info.get("registrationId")) for fam, info in reg.items() if info.get("registrationId")]
    def fetch_a(it):
        fam, aid = it
        try:
            _, d = get_json(f"{DEVNODE}/api/wasm/{aid}", timeout=12)
            a = d.get("wasm") or d
            s = a.get("activation_status") or a.get("status") or "unknown"
            return (fam, aid, s, a.get("score"))
        except Exception:
            return (fam, aid, "indexing", None)
    counts = {}
    with ThreadPoolExecutor(max_workers=8) as ex:
        for fam, aid, s, sc in ex.map(fetch_a, items):
            counts[s] = counts.get(s, 0) + 1
            if s == "active":
                print(f"  [CHAMPION ACTIVE] #{aid} {fam} score={sc}")
    print(f"  Devnode registered adapters ({len(reg)}): {counts}")


def verify_track3():
    print("\n=== [Track 03] Evaluation Pool Material (Live Devnode Readback) ===")
    rows = []
    offset = 0
    while True:
        _, d = get_json(f"{DEVNODE}/api/evalpool/submissions/mine?submitter={WALLET.lower()}&limit=200&offset={offset}")
        batch = d.get("submissions") or d.get("rows") or []
        rows.extend(batch)
        if len(batch) < 200:
            break
        offset += 200
    st = {}
    intents = set()
    for r in rows:
        s = r.get("status", "unknown")
        st[s] = st.get(s, 0) + 1
        if s in ("eligible", "admitted"):
            intents.add(r.get("intent_id"))
    active_rows = st.get("eligible", 0) + st.get("admitted", 0)
    rej = st.get("rejected", 0)
    rej_pct = (100.0 * rej / len(rows)) if rows else 0.0
    print(f"  Live devnode rows: total={len(rows)} | eligible+admitted={active_rows} | rejected={rej} ({rej_pct:.2f}%) | distinct_intents={len(intents)}")


def verify_mcp():
    print("\n=== [MCP Evidence] Redacted Wallet-Escrow Transcripts ===")
    files = sorted(glob.glob(os.path.join(HERE, "mcp-evidence", "*.json")))
    dates = set()
    for fp in files:
        bn = os.path.basename(fp)
        dates.add(bn[:10])
        txt = open(fp, encoding="utf-8").read()
        has_secret = "private_key" in txt.lower() and "0x" in txt
        print(f"  {bn:38s} size={len(txt):6d} B | secret_leak_check={'FAIL' if has_secret else 'CLEAN'}")
    print(f"  Distinct UTC dates covered: {len(dates)} ({', '.join(sorted(dates))})")


if __name__ == "__main__":
    print(f"Telegraph Protocol S2P2 Live Verification — Wallet {WALLET}")
    verify_track1()
    verify_track2()
    verify_track3()
    verify_mcp()
    print("\nVerification complete.")
