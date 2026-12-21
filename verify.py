#!/usr/bin/env python3
"""
Telegraph Protocol Season II · Part 2 — One-Command Zero-Dependency Live Verifier (`boowenchen`)

Run with standard Python 3 (zero pip installs, zero API keys, zero private keys):
    python3 verify.py

Verifies live against Cloudflare Workers edge runtime & devnode.telegraphprotocol.com:
  1. Track 01 Miners: /health + sample live routes + devnode on-chain active/unknown/disqualified status
  2. Track 02 Adapters: devnode registration status, champion wins, file-size & manifest hash match
  3. Track 03 Eval Pool: live devnode admitted/eligible count & distinct canonical intents
  4. Telegraph MCP Evidence: verifies multi-day UTC redacted wallet-escrow transcripts

Exits with code 0 only if all live checks succeed without unreachable/mismatch failures; otherwise exits 1.
"""
import glob
import hashlib
import json
import os
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

WALLET = "0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B"
WORKER = "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev"
DEVNODE = "https://devnode.telegraphprotocol.com"
UA = "Mozilla/5.0 TelegraphVerify/1.1"
HERE = os.path.dirname(os.path.abspath(__file__))


def get_json(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, json.loads(r.read().decode("utf-8"))


def verify_track1():
    print("\n=== [Track 01] Miners & Cloudflare Workers Edge Runtime ===")
    failures = []
    try:
        st, health = get_json(f"{WORKER}/health", timeout=15)
        print(f"  Worker /health: HTTP {st} -> status={health.get('status')} routes={health.get('routes')}")
        if st != 200 or health.get("status") != "ok":
            failures.append(f"Worker /health unhealthy: {st}")
    except Exception as e:
        print(f"  Worker /health: UNREACHABLE ({e})")
        failures.append(f"Worker /health unreachable: {e}")

    probes = [
        "/m/fx-frankfurter?from_currency=USD&to_currency=EUR&amount=100",
        "/m/crypto-coinbase?symbol=BTC",
        "/m/btc-hashprice?block_height=870000",
        "/m/stock-yahoo?ticker=AAPL",
        "/m/reserves-defillama?asset=WBTC",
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
    if ok < len(probes):
        failures.append(f"Edge sample probes failed: {ok}/{len(probes)}")

    reg_path = os.path.join(HERE, "miners", "registered-miners.json")
    if not os.path.exists(reg_path):
        failures.append("miners/registered-miners.json missing")
        return failures

    reg = json.load(open(reg_path, encoding="utf-8"))
    items = [(slug, info.get("registrationId"), info.get("yamlHash")) for slug, info in reg.items() if info.get("registrationId")]

    def fetch_m(it):
        slug, mid, exp_hash = it
        try:
            _, d = get_json(f"{DEVNODE}/api/miners/{mid}", timeout=15)
            m = d.get("miner") or {}
            st_val = m.get("activation_status") or "unknown"
            dq = (st_val == "disqualified") or bool(m.get("disqualified"))
            live_hash = (m.get("yaml_hash") or "").lower().removeprefix("0x")
            exp_clean = (exp_hash or "").lower().removeprefix("0x")
            hash_ok = (not exp_clean) or (not live_hash) or (live_hash == exp_clean)
            return (slug, mid, st_val, dq, True, hash_ok)
        except Exception:
            return (slug, mid, "unreachable", None, False, False)

    counts = {}
    disq = 0
    unreachable = 0
    hash_mismatch = 0
    with ThreadPoolExecutor(max_workers=12) as ex:
        for slug, mid, s, dq, reachable, hash_ok in ex.map(fetch_m, items):
            counts[s] = counts.get(s, 0) + 1
            if not reachable:
                unreachable += 1
            else:
                if dq:
                    disq += 1
                if not hash_ok:
                    hash_mismatch += 1

    disq_label = "UNKNOWN (all unreachable)" if unreachable == len(items) else str(disq)
    print(
        f"  Devnode registered miners ({len(items)}): {counts} | "
        f"disqualified={disq_label} | unreachable={unreachable} | yaml_hash_mismatches={hash_mismatch}"
    )
    if unreachable > 0:
        failures.append(f"Track 01 devnode unreachable for {unreachable}/{len(items)} miners")
    if disq > 0:
        failures.append(f"Track 01 disqualified miners detected: {disq}")
    if hash_mismatch > 0:
        failures.append(f"Track 01 YAML hash mismatches: {hash_mismatch}")
    return failures


def verify_track2():
    print("\n=== [Track 02] Evaluator Adapters (LoRA-v2) ===")
    failures = []
    reg_path = os.path.join(HERE, "adapters", "registered-adapters.json")
    if not os.path.exists(reg_path):
        print("  adapters/registered-adapters.json not found")
        return ["adapters/registered-adapters.json missing"]

    reg = json.load(open(reg_path, encoding="utf-8"))
    items = [(fam, info) for fam, info in reg.items() if info.get("registrationId")]

    def fetch_a(it):
        fam, info = it
        aid = info["registrationId"]
        exp_keccak = (info.get("keccak256") or "").lower().removeprefix("0x")
        exp_size = info.get("size_bytes")
        local_fp = os.path.join(HERE, "adapters", f"{fam}.safetensors")
        local_ok = os.path.isfile(local_fp) and (exp_size is None or os.path.getsize(local_fp) == exp_size)
        try:
            _, d = get_json(f"{DEVNODE}/api/wasm/{aid}", timeout=15)
            a = d.get("wasm") or d
            s = a.get("activation_status") or a.get("status") or "unknown"
            live_hash = (a.get("wasm_hash") or a.get("hash") or "").lower().removeprefix("0x")
            hash_match = bool(live_hash) and (live_hash == exp_keccak)
            return (fam, aid, s, a.get("score"), True, local_ok, hash_match)
        except Exception:
            return (fam, aid, "unreachable", None, False, local_ok, False)

    counts = {}
    unreachable = 0
    local_bad = 0
    hash_bad = 0
    with ThreadPoolExecutor(max_workers=8) as ex:
        for fam, aid, s, sc, reachable, local_ok, hash_match in ex.map(fetch_a, items):
            counts[s] = counts.get(s, 0) + 1
            if not reachable:
                unreachable += 1
            elif not hash_match:
                hash_bad += 1
            if not local_ok:
                local_bad += 1
            if s == "active":
                print(f"  [CHAMPION ACTIVE] #{aid} {fam} score={sc} keccak_match={hash_match}")

    print(
        f"  Devnode registered adapters ({len(items)}): {counts} | "
        f"unreachable={unreachable} | local_file_bad={local_bad} | onchain_keccak_mismatch={hash_bad}"
    )
    if unreachable > 0:
        failures.append(f"Track 02 devnode unreachable for {unreachable}/{len(items)} adapters")
    if local_bad > 0:
        failures.append(f"Track 02 local safetensors missing/size mismatch: {local_bad}")
    if hash_bad > 0:
        failures.append(f"Track 02 on-chain Keccak-256 hash mismatch: {hash_bad}")
    return failures


def verify_track3():
    print("\n=== [Track 03] Evaluation Pool Material (Live Devnode Readback) ===")
    failures = []
    rows = []
    offset = 0
    try:
        while True:
            _, d = get_json(
                f"{DEVNODE}/api/evalpool/submissions/mine?submitter={WALLET.lower()}&limit=200&offset={offset}",
                timeout=25,
            )
            batch = d.get("submissions") or d.get("rows") or []
            rows.extend(batch)
            if len(batch) < 200:
                break
            offset += 200
    except Exception as e:
        print(f"  Devnode Eval Pool readback: UNREACHABLE ({e})")
        return [f"Track 03 devnode readback failed: {e}"]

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
    print(
        f"  Live devnode rows: total={len(rows)} | eligible+admitted={active_rows} "
        f"| rejected={rej} ({rej_pct:.2f}%) | distinct_intents={len(intents)}"
    )
    if active_rows == 0:
        failures.append("Track 03 returned 0 active rows")
    return failures


def verify_mcp():
    print("\n=== [MCP Evidence] Redacted Wallet-Escrow Transcripts ===")
    failures = []
    files = sorted(glob.glob(os.path.join(HERE, "mcp-evidence", "*.json")))
    dates = set()
    for fp in files:
        bn = os.path.basename(fp)
        dates.add(bn[:10])
        txt = open(fp, encoding="utf-8").read()
        has_secret = "private_key" in txt.lower() and "0x" in txt
        sha = hashlib.sha256(txt.encode("utf-8")).hexdigest()[:12]
        print(f"  {bn:38s} size={len(txt):6d} B | sha256={sha} | secret_leak_check={'FAIL' if has_secret else 'CLEAN'}")
        if has_secret:
            failures.append(f"Potential secret detected in {bn}")
    print(f"  Distinct UTC dates covered: {len(dates)} ({', '.join(sorted(dates))})")
    if len(dates) < 2:
        failures.append(f"Expected >=2 distinct UTC dates of MCP evidence, found {len(dates)}")
    return failures


if __name__ == "__main__":
    print(f"Telegraph Protocol S2P2 Live Verification — Wallet {WALLET}")
    all_failures = []
    all_failures.extend(verify_track1())
    all_failures.extend(verify_track2())
    all_failures.extend(verify_track3())
    all_failures.extend(verify_mcp())
    if all_failures:
        print("\nVERIFICATION FAILED:")
        for f in all_failures:
            print(f"  - {f}")
        sys.exit(1)
    print("\nVerification complete: ALL CHECKS PASSED.")
    sys.exit(0)
