#!/usr/bin/env python3
"""
Telegraph Protocol Season II · Part 2 — One-Command Zero-Dependency Live Verifier (`boowenchen`)

Run with standard Python 3 (zero pip installs, zero API keys, zero private keys):
    python3 verify.py

Fail-closed verification against Cloudflare Workers edge runtime, local artifacts, and devnode.telegraphprotocol.com:
  1. Track 01 Miners: /health (routes >= 88) + adversarial anti-fabrication probes + devnode on-chain identity/status/YAML hash match
  2. Track 02 Adapters: full pure-Python Ethereum Keccak-256 recomputation of every local `.safetensors` file
     matched against BOTH manifest and live devnode `wasm_hash`, plus registration/status breakdown
  3. Track 03 Eval Pool: live devnode admitted/eligible count & distinct canonical intents
  4. Telegraph MCP Evidence: verifies multi-day UTC redacted wallet-escrow transcripts
"""
import glob
import hashlib
import json
import os
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

WALLET = "0x4CDeE4CE5a3FE761cf2b9bDFfaF650476557B95B"
WORKER = "https://telegraph-s2p2-miners.sidecoo-b20-guard-worker.workers.dev"
DEVNODE = "https://devnode.telegraphprotocol.com"
UA = "Mozilla/5.0 TelegraphVerify/1.2"
HERE = os.path.dirname(os.path.abspath(__file__))


# --- Pure-Python zero-dependency Ethereum Keccak-256 (original Keccak padding 0x01) ---
_KECCAK_RC = [
    0x0000000000000001, 0x0000000000008082, 0x800000000000808A, 0x8000000080008000,
    0x000000000000808B, 0x0000000080000001, 0x8000000080008081, 0x8000000000008009,
    0x000000000000008A, 0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
    0x000000008000808B, 0x800000000000008B, 0x8000000000008089, 0x8000000000008003,
    0x8000000000008002, 0x8000000000000080, 0x000000000000800A, 0x800000008000000A,
    0x8000000080008081, 0x8000000000008080, 0x0000000080000001, 0x8000000080008008,
]
_KECCAK_ROT = [
    [0, 36, 3, 41, 18], [1, 44, 10, 45, 2], [62, 6, 43, 15, 61],
    [28, 55, 25, 21, 56], [27, 20, 39, 8, 14],
]
_M64 = (1 << 64) - 1


def _keccak_f1600(st):
    for rc in _KECCAK_RC:
        c = [st[x] ^ st[x + 5] ^ st[x + 10] ^ st[x + 15] ^ st[x + 20] for x in range(5)]
        d = [c[(x - 1) % 5] ^ (((c[(x + 1) % 5] << 1) | (c[(x + 1) % 5] >> 63)) & _M64) for x in range(5)]
        for i in range(25):
            st[i] ^= d[i % 5]
        b = [0] * 25
        for x in range(5):
            for y in range(5):
                r = _KECCAK_ROT[x][y]
                v = st[x + 5 * y]
                b[y + 5 * ((2 * x + 3 * y) % 5)] = ((v << r) | (v >> (64 - r))) & _M64 if r else v
        for x in range(5):
            for y in range(5):
                st[x + 5 * y] = b[x + 5 * y] ^ ((~b[((x + 1) % 5) + 5 * y] & _M64) & b[((x + 2) % 5) + 5 * y])
        st[0] ^= rc


def keccak256_file(path: str) -> str:
    # Fast path 1: optional installed crypto libraries
    try:
        from Crypto.Hash import keccak as _pycrypto_keccak  # type: ignore
        k = _pycrypto_keccak.new(digest_bits=256)
        with open(path, "rb") as f:
            for ch in iter(lambda: f.read(1 << 20), b""):
                k.update(ch)
        return k.hexdigest()
    except Exception:
        pass
    try:
        from eth_hash.auto import keccak as _eth_keccak  # type: ignore
        return _eth_keccak(open(path, "rb").read()).hex()
    except Exception:
        pass
    # Fast path 2: Foundry `cast keccak` binary (if installed on PATH or ~/.foundry/bin)
    cast_bin = shutil.which("cast") or os.path.expanduser("~/.foundry/bin/cast")
    if not os.path.isfile(cast_bin) and os.path.isfile(cast_bin + ".exe"):
        cast_bin = cast_bin + ".exe"
    if cast_bin and os.path.isfile(cast_bin):
        try:
            with open(path, "rb") as f:
                r = subprocess.run([cast_bin, "keccak"], stdin=f, capture_output=True, timeout=30)
            if r.returncode == 0:
                h = r.stdout.decode("utf-8", "replace").strip().lower().removeprefix("0x")
                if len(h) == 64:
                    return h
        except Exception:
            pass
    # Zero-dependency pure-Python Ethereum Keccak-256 fallback
    rate = 136
    st = [0] * 25
    buf = bytearray()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(1 << 16)
            if not chunk:
                break
            buf.extend(chunk)
            off = 0
            n = len(buf)
            while off + rate <= n:
                blk = buf[off : off + rate]
                for i in range(17):
                    st[i] ^= int.from_bytes(blk[8 * i : 8 * i + 8], "little")
                _keccak_f1600(st)
                off += rate
            if off:
                del buf[:off]
    # Keccak-256 domain separator 0x01 ... 0x80
    buf.append(0x01)
    while len(buf) < rate:
        buf.append(0x00)
    buf[-1] |= 0x80
    for i in range(17):
        st[i] ^= int.from_bytes(buf[8 * i : 8 * i + 8], "little")
    _keccak_f1600(st)
    out = bytearray()
    for i in range(4):
        out.extend(st[i].to_bytes(8, "little"))
    return out.hex()


def get_json(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, json.loads(r.read().decode("utf-8"))


def verify_track1():
    print("\n=== [Track 01] Miners & Cloudflare Workers Edge Runtime ===")
    failures = []
    try:
        st, health = get_json(f"{WORKER}/health", timeout=15)
        routes_n = int(health.get("routes") or 0)
        print(f"  Worker /health: HTTP {st} -> status={health.get('status')} routes={routes_n}")
        if st != 200 or health.get("status") != "ok" or routes_n < 88:
            failures.append(f"Worker /health invalid (status={st}, routes={routes_n}, expected >=88)")
    except Exception as e:
        print(f"  Worker /health: UNREACHABLE ({e})")
        failures.append(f"Worker /health unreachable: {e}")

    probes = [
        "/m/fx-frankfurter?from_currency=USD&to_currency=EUR&amount=100",
        "/m/crypto-coinbase?symbol=BTC",
        "/m/btc-hashprice?block_height=870000",
        "/m/stock-yahoo?ticker=AAPL",
        "/m/reserves-defillama?asset=WBTC",
        "/m/beacon-val?validator_index=0",
        "/m/malware-cymru?indicator=275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f",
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
            m = d.get("miner")
            if not isinstance(m, dict) or not m.get("activation_status"):
                return (slug, mid, "invalid_payload", None, False, False)
            st_val = str(m["activation_status"])
            dq = (st_val == "disqualified") or bool(m.get("disqualified"))
            live_hash = (m.get("yaml_hash") or "").lower().removeprefix("0x")
            exp_clean = (exp_hash or "").lower().removeprefix("0x")
            hash_ok = bool(live_hash) and bool(exp_clean) and (live_hash == exp_clean)
            return (slug, mid, st_val, dq, True, hash_ok)
        except Exception:
            return (slug, mid, "unreachable", None, False, False)

    counts = {}
    disq = 0
    unverified = 0
    hash_mismatch = 0
    with ThreadPoolExecutor(max_workers=12) as ex:
        for slug, mid, s, dq, verified, hash_ok in ex.map(fetch_m, items):
            counts[s] = counts.get(s, 0) + 1
            if not verified:
                unverified += 1
            else:
                if dq:
                    disq += 1
                if not hash_ok:
                    hash_mismatch += 1

    disq_label = "UNKNOWN (unverified)" if unverified == len(items) else str(disq)
    print(
        f"  Devnode registered miners ({len(items)}): {counts} | "
        f"disqualified={disq_label} | unverified={unverified} | yaml_hash_mismatches={hash_mismatch}"
    )
    if unverified > 0:
        failures.append(f"Track 01 devnode unverified/invalid for {unverified}/{len(items)} miners")
    if counts.get("active", 0) == 0:
        failures.append("Track 01 has 0 active miners")
    if disq > 0:
        failures.append(f"Track 01 disqualified miners detected: {disq}")
    if hash_mismatch > 0:
        failures.append(f"Track 01 YAML hash mismatches: {hash_mismatch}")
    return failures


def verify_track2():
    print("\n=== [Track 02] Evaluator Adapters (LoRA-v2, Real Keccak-256 Check) ===")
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
        local_fp = os.path.join(HERE, info["file"]) if info.get("file") else os.path.join(HERE, "adapters", f"{fam}.safetensors")
        local_hash_ok = False
        if os.path.isfile(local_fp) and (exp_size is None or os.path.getsize(local_fp) == exp_size) and exp_keccak:
            local_hash_ok = keccak256_file(local_fp).lower() == exp_keccak
        try:
            _, d = get_json(f"{DEVNODE}/api/wasm/{aid}", timeout=15)
            a = d.get("wasm") if isinstance(d.get("wasm"), dict) else d
            s = a.get("activation_status") or a.get("status")
            if not s:
                return (fam, aid, "invalid_payload", None, False, local_hash_ok, False)
            live_hash = (a.get("wasm_hash") or a.get("hash") or "").lower().removeprefix("0x")
            hash_match = bool(live_hash) and bool(exp_keccak) and (live_hash == exp_keccak)
            return (fam, aid, str(s), a.get("score"), True, local_hash_ok, hash_match)
        except Exception:
            return (fam, aid, "unreachable", None, False, local_hash_ok, False)

    counts = {}
    unverified = 0
    local_bad = 0
    hash_bad = 0
    with ThreadPoolExecutor(max_workers=8) as ex:
        for fam, aid, s, sc, verified, local_hash_ok, hash_match in ex.map(fetch_a, items):
            counts[s] = counts.get(s, 0) + 1
            if not verified:
                unverified += 1
            elif not hash_match:
                hash_bad += 1
            if not local_hash_ok:
                local_bad += 1
            if s == "active":
                print(f"  [CHAMPION ACTIVE] #{aid} {fam} score={sc} keccak_verified={local_hash_ok and hash_match}")

    print(
        f"  Devnode registered adapters ({len(items)}): {counts} | "
        f"unverified={unverified} | local_keccak_mismatch={local_bad} | onchain_keccak_mismatch={hash_bad}"
    )
    if unverified > 0:
        failures.append(f"Track 02 devnode unverified/invalid for {unverified}/{len(items)} adapters")
    if local_bad > 0:
        failures.append(f"Track 02 local safetensors missing or Keccak-256 mismatch: {local_bad}")
    if hash_bad > 0:
        failures.append(f"Track 02 on-chain Keccak-256 hash mismatch: {hash_bad}")
    if counts.get("active", 0) + counts.get("pending", 0) == 0:
        failures.append("Track 02 has 0 active or pending adapters (all rejected/unverified)")
    return failures


def verify_track3():
    print("\n=== [Track 03] Evaluation Pool Material (Live Devnode Readback) ===")
    failures = []
    rows = []
    offset = 0
    try:
        while True:
            _, d = get_json(
                f"{DEVNODE}/api/evalpool/submissions/mine?submitter={WALLET.lower()}&limit=2000&offset={offset}",
                timeout=30,
            )
            batch = d.get("submissions") or d.get("rows") or []
            rows.extend(batch)
            if len(batch) < 2000:
                break
            offset += len(batch)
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
    if active_rows == 0 or len(intents) == 0:
        failures.append("Track 03 returned 0 active rows or 0 intents")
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


def verify_judge_probes():
    print("\n=== [Judge Deep Audit] Adversarial, Expansion & Infrastructure Probes ===")
    failures = []
    # 1. Adversarial + New Expansion Miner live probes (including strict HTTP 400 checks!)
    judge_cases = [
        ("Fact-check false claim rejected", "/m/wiki-factcheck?claim=Humans+use+only+10+percent+of+their+brains", 200, "false"),
        ("Anti-fabrication: Goldfish 3-sec myth rejected", "/m/wiki-factcheck?claim=Goldfish+only+have+a+three-second+memory", 200, "false"),
        ("Anti-fabrication: bare UPS tracking returns UNVERIFIED", "/m/package-status?question=Has+UPS+package+1Z999AA10123456784+been+delivered%3F", 200, "unverified"),
        ("Anti-fabrication: bare Best Buy SKU returns UNVERIFIED", "/m/sku-stock?question=Is+SKU+B08N5WRWNW+in+stock+at+Best+Buy%3F", 200, "unverified"),
        ("Anti-fabrication: bare order return query returns UNVERIFIED", "/m/return-policy?question=Is+order+ORD-99812+eligible+for+a+full+refund%3F", 200, "unverified"),
        ("Anti-fabrication: bare PO query returns UNVERIFIED", "/m/purchase-verify?question=Does+PO+44871+match+the+invoice%3F", 200, "unverified"),
        ("OFAC SDN + UN Sanctions live match", "/m/sanctions-un?question=Screen+Vladimir+Putin+for+OFAC+sanctions", 200, "match"),
        ("CVE Triage NVD + FIRST EPSS + CISA KEV", "/m/cve-github?question=Triage+CVE-2024-3094", 200, "epss"),
        ("FDA false cure claim rejected", "/m/fda-openfda?claim=Ibuprofen+cures+cancer", 200, "false"),
        ("SEC EDGAR XBRL live AAPL + market_cap_usd", "/m/sec-xbrl?ticker=AAPL", 200, "market_cap_usd"),
        ("Open-Meteo Air Quality Tokyo", "/m/air-quality?location=Tokyo", 200, "us aqi"),
        ("NOAA/NWS Storm Alerts CA + risk_score", "/m/storm-alert?location=CA", 200, "risk_score"),
        ("Literature Research Synthesis (evidence-grounded)", "/m/epmc-synthesis?query=CRISPR+sickle+cell", 200, "papers"),
        ("Deterministic Purchase Discrepancy", "/m/purchase-verify?query=3+x+%2424.99+with+10%25+discount+and+8%25+tax+and+%245+shipping+charged+%2485.00", 200, "discrepancy"),
        ("Deterministic Cloud S3 Egress", "/m/cloud-usage?query=Calculate+monthly+egress+cost+for+12.5+TB+AWS+S3+outbound", 200, "1103.50"),
        ("Deterministic Contract SLA Breach", "/m/contract-audit?clause=99.9%25+SLA+over+30+days+with+60+minutes+of+downtime", 200, "breach"),
        ("Telegraph Docs Spec Check", "/m/telegraph-docs?question=What+is+the+Sepolia+Diamond+address", 200, "0x72a70e949362670bf8bcead24efc5b8f950aa08b"),
        ("ISO 7812 Luhn Card Verification", "/m/payment-verify?question=Verify+card+4532015112830366+expiry+12%2F2028", 200, "valid"),
        ("SWC-115 Smart Contract Audit", "/m/sc-audit?question=function+sweep()+external+%7B+require(tx.origin+%3D%3D+owner)%3B+%7D", 200, "vulnerable"),
        ("SKU ATP Inventory Math", "/m/sku-stock?question=SKU-401+has+120+units+on-hand%2C+35+reserved%2C+10+safety+stock%3B+ordered+60+units", 200, "in_stock"),
        ("Server Uptime SLA Math", "/m/uptime-monitor?question=99.9%25+SLA+over+30+days+with+18+minutes+of+unplanned+downtime", 200, "compliant"),
        ("Omni Multi-Intent Live ASX Quote (BHP.AX)", "/omni/stock-asx?question=What+is+the+current+ASX+share+price+of+BHP.AX", 200, "bhp"),
        ("Omni Multi-Intent GLEIF Corporate Registry", "/omni/corp-registry?question=Look+up+Apple+Inc+GLEIF+LEI+status", 200, "lei"),
        ("Omni Multi-Intent Threat IP Reputation", "/omni/threat-ip?question=Check+IP+8.8.8.8+threat+reputation", 200, "clean"),
        ("Omni Multi-Intent Code Patch Verify", "/omni/eval/code-patch-verify?question=Patch+changes+x+%3C+n+to+x+%3C%3D+n+causing+out-of-bounds+array+access+at+index+n", 200, "rejected"),
        ("Strict HTTP 400 on missing params", "/m/evm-balance", 400, "error"),
    ]
    passed = 0
    for label, path, exp_code, needle in judge_cases:
        try:
            req = urllib.request.Request(f"{WORKER}{path}", headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=18) as r:
                code, body = r.status, r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            code, body = e.code, e.read().decode("utf-8", "replace")
        except Exception as e:
            code, body = 0, str(e)
        ok = (code == exp_code) and (needle in body.lower())
        if ok:
            passed += 1
            print(f"  [PASS] {label} (HTTP {code})")
        else:
            print(f"  [FAIL] {label} (HTTP {code}, expected {exp_code} containing '{needle}')")
            failures.append(f"Judge probe failed: {label} (HTTP {code})")
    print(f"  Judge Track 01 deep probes: {passed}/{len(judge_cases)} PASSED")

    # 2. Permanent Named Tunnel health for Track 02 Wave 5 adapterexec runtime
    try:
        st, h = get_json("https://t2.sidecoo.com/health", timeout=15)
        print(f"  Track 02 Named Tunnel (t2.sidecoo.com/health): HTTP {st} -> {json.dumps(h)[:140]}")
        if st != 200:
            failures.append(f"Named Tunnel health returned HTTP {st}")
    except Exception as e:
        print(f"  Track 02 Named Tunnel (t2.sidecoo.com/health): UNREACHABLE ({e})")
        failures.append(f"Named Tunnel unreachable: {e}")

    # 3. Wave 5 Public-Benchmark Adapter Reports (if present)
    w5_reports = sorted(glob.glob(os.path.join(HERE, "adapters", "wave5", "*.wave5.json")))
    if w5_reports:
        print(f"  Wave 5 Public-Benchmark Adapter Reports ({len(w5_reports)} found):")
        for rp in w5_reports:
            d = json.load(open(rp, encoding="utf-8"))
            ad = d.get("adapter") or {}
            fd = d.get("foundation") or {}
            print(
                f"    {d.get('intent'):24s} | Base={fd.get('test_a_acc',0)*100:5.1f}% -> "
                f"Adapter={ad.get('test_a_acc',0)*100:5.1f}% (delta={ad.get('test_a_delta',0)*100:+5.1f}%, "
                f"p={ad.get('mcnemar_p',1.0):.2e}) | TestB_delta={ad.get('test_b_delta',0)*100:+5.1f}% | "
                f"Guard_drop={ad.get('guard_drop',0)*100:+4.1f}% | gate={d.get('gate_passed')}"
            )

    # 4. v6_natural Dual-Regime Series Gate Report (if present)
    v6_rep = os.path.join(HERE, "adapters", "v6_natural", "GATE_REPORT_V6_NATURAL_ALL.json")
    if os.path.isfile(v6_rep):
        d = json.load(open(v6_rep, encoding="utf-8"))
        fams = d.get("families") or {}
        shipped = sorted((k, v) for k, v in fams.items() if v.get("status") == "PASS_SHIP")
        print(f"  v6_natural Dual-Regime Gate Report ({len(shipped)} PASS_SHIP / {len(fams)} evaluated):")
        for fam, r in shipped:
            print(
                f"    {fam:28s} | NoRef={r.get('base_ext_noref_acc',0):5.1f}% -> {r.get('tuned_ext_noref_acc',0):5.1f}% "
                f"({r.get('net_gain_pct',0):+5.1f}%) | Ref={r.get('tuned_ext_ref_acc',0):5.1f}% | "
                f"Guard={r.get('guard_acc',0):5.1f}% (drop={r.get('guard_drop_pairs',0):+d})"
            )
    return failures


if __name__ == "__main__":
    judge_mode = "--judge" in sys.argv
    print(f"Telegraph Protocol S2P2 Live Verification ({'JUDGE AUDIT MODE' if judge_mode else 'STANDARD'}) — Wallet {WALLET}")
    all_failures = []
    all_failures.extend(verify_track1())
    if judge_mode:
        all_failures.extend(verify_judge_probes())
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
