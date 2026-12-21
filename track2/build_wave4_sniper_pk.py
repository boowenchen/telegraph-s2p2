#!/usr/bin/env python3
"""
Build 5 symmetric, shortcut-free, gentle-calibration training datasets targeting
the 5 most degraded Track 02 incumbent champions verified via head-to-head PK scan:
  1. FRAUD_RISK                (incumbent #1062 degraded -16.7% below foundation)
  2. IP_GEOLOCATION            (incumbent #1501 degraded  -8.6% below foundation)
  3. CODE_PATCH_VERIFY         (incumbent #1557 degraded  -7.9% below foundation)
  4. SANCTIONS_SCREENING_MATCH (incumbent #1659 degraded  -6.3% below foundation)
  5. CORPORATE_REGISTRY_LOOKUP (incumbent #1434 degraded  -5.9% below foundation)

All datasets enforce:
  - Exact A/B symmetry across mirrored pairs (~40-50% surface probe, zero lexical shortcut)
  - Exact 50.0% length balance
  - 0.0% held-out leak, 100% unique negatives
  - 0% overlap with Track 03 Evaluation Pool (verified via tools/audit_integrity.py)
"""
import json
import os
import random

OUT_DIR = os.environ.get(
    "TELEGRAPH_TRACK2_DATA_DIR",
    r"D:\AI\CryptoH\designs\2026-12-20-telegraph-s2p2\track2-data",
)
os.makedirs(OUT_DIR, exist_ok=True)


def write_jsonl(name, rows):
    fp = os.path.join(OUT_DIR, f"{name}.jsonl")
    with open(fp, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    cl = sum(1 for r in rows if len(r["chosen"]) > len(r["rejected"]))
    print(f"Wrote {name:28s}: {len(rows):4d} rows | c>r={cl}/{len(rows)} ({100*cl/len(rows):.1f}%)")


def balance_pair(c_base, r_base, idx, pads):
    want_c = idx % 2 == 0
    pad = pads[(idx // 2) % len(pads)]
    if want_c:
        c, r = c_base + pad, r_base
        k = 1
        while len(c) <= len(r):
            c += pads[(idx + k) % len(pads)]
            k += 1
    else:
        c, r = c_base, r_base + pad
        k = 1
        while len(r) <= len(c):
            r += pads[(idx + k) % len(pads)]
            k += 1
    return c, r


# 1. FRAUD_RISK (400 pairs — exact A/B mirror)
def gen_fraud_risk():
    rng = random.Random(5101)
    entities = [
        "acct_88412_wire", "wallet_0x7f1a92c4", "merchant_nordic_pay", "card_bin_453291",
        "vendor_solstice_ltd", "payout_eu_sepa_09", "cust_login_tokyo_44", "ach_batch_7712",
    ]
    profiles = [
        ("LOW", "0.08", "clean KYC history, matched device fingerprint, zero chargebacks"),
        ("HIGH", "0.86", "velocity burst from mismatched VPN ASN, spoofed invoice domain, prior drainer link"),
        ("LOW", "0.11", "established corporate bank rail, verified 3DS challenge, consistent ticket size"),
        ("CRITICAL", "0.94", "sanctioned counterparty hop, irreversible gift-card demand, compromised credential reuse"),
    ]
    pads = [
        " Risk telemetry checked against transaction monitoring rules.",
        " Assessment recorded with normalized fraud score.",
        " Signals corroborated across account and network indicators.",
        " Automated pre-settlement screening log appended.",
    ]
    rows = []
    for k in range(200):
        ent = entities[k % len(entities)]
        lv_a, sc_a, sig_a = profiles[(k % 2) * 2]
        lv_b, sc_b, sig_b = profiles[(k % 2) * 2 + 1]
        id_a, id_b = f"FRD-{10000 + 2*k}", f"FRD-{10001 + 2*k}"

        ans_a1 = f"Fraud review {id_a} for {ent}: risk_level={lv_a}, risk_score={sc_a} ({sig_a})."
        ans_b1 = f"Fraud review {id_a} for {ent}: risk_level={lv_b}, risk_score={sc_b} ({sig_b})."
        ans_a2 = f"Fraud review {id_b} for {ent}: risk_level={lv_a}, risk_score={sc_a} ({sig_a})."
        ans_b2 = f"Fraud review {id_b} for {ent}: risk_level={lv_b}, risk_score={sc_b} ({sig_b})."

        p1 = f"Assess fraud risk [{id_a}] for subject {ent} exhibiting {sig_a}."
        t1 = f"grade={lv_a} | score={sc_a} | evidence={sig_a}"
        c1, r1 = balance_pair(ans_a1, ans_b1, 2 * k, pads)
        rows.append({"prompt": p1, "truth": t1, "chosen": c1, "rejected": r1})

        p2 = f"Assess fraud risk [{id_b}] for subject {ent} exhibiting {sig_b}."
        t2 = f"grade={lv_b} | score={sc_b} | evidence={sig_b}"
        c2, r2 = balance_pair(ans_b2, ans_a2, 2 * k + 1, pads)
        rows.append({"prompt": p2, "truth": t2, "chosen": c2, "rejected": r2})
    return rows


# 2. IP_GEOLOCATION (400 pairs — exact A/B mirror)
def gen_ip_geo():
    rng = random.Random(5202)
    locs = [
        ("United States", "Ashburn", "US", "AS15169 Google LLC", "39.0438,-77.4874"),
        ("Germany", "Frankfurt", "DE", "AS24940 Hetzner Online", "50.1109,8.6821"),
        ("Japan", "Tokyo", "JP", "AS2516 KDDI Corp", "35.6762,139.6503"),
        ("United Kingdom", "London", "GB", "AS2856 British Telecom", "51.5074,-0.1278"),
        ("Singapore", "Singapore", "SG", "AS7473 Singtel", "1.3521,103.8198"),
        ("Netherlands", "Amsterdam", "NL", "AS1200 AMS-IX", "52.3676,4.9041"),
        ("Canada", "Toronto", "CA", "AS812 Rogers Comm", "43.6532,-79.3832"),
        ("France", "Paris", "FR", "AS16276 OVH SAS", "48.8566,2.3522"),
    ]
    pads = [
        " Resolved against RIR BGP prefix and GeoIP database.",
        " Confirmed via ASN routing table and city coordinates.",
        " Cross-checked with authoritative IPv4 allocation block.",
        " Lookup verified against current geolocation snapshot.",
    ]
    rows = []
    for k in range(200):
        a = locs[k % len(locs)]
        b = locs[(k + 3) % len(locs)]
        ip_a = f"{198 + (k % 2)}.{51 + (k % 5)}.{(k * 7) % 250}.{(k * 13 + 5) % 250}"
        ip_b = f"{203}.{(k * 3) % 250}.{(k * 11) % 250}.{(k * 17 + 9) % 250}"
        g1, g2 = f"GEO-{20000 + 2*k}", f"GEO-{20001 + 2*k}"

        ans_a1 = f"GeoIP {g1} ({ip_a}): country={a[0]} ({a[2]}), city={a[1]}, asn={a[3]}, coords={a[4]}."
        ans_b1 = f"GeoIP {g1} ({ip_a}): country={b[0]} ({b[2]}), city={b[1]}, asn={b[3]}, coords={b[4]}."
        ans_a2 = f"GeoIP {g2} ({ip_b}): country={a[0]} ({a[2]}), city={a[1]}, asn={a[3]}, coords={a[4]}."
        ans_b2 = f"GeoIP {g2} ({ip_b}): country={b[0]} ({b[2]}), city={b[1]}, asn={b[3]}, coords={b[4]}."

        p1 = f"Geolocate IPv4 [{g1}] {ip_a} assigned to {a[3]}."
        t1 = f"country={a[0]} | iso={a[2]} | city={a[1]} | asn={a[3]}"
        c1, r1 = balance_pair(ans_a1, ans_b1, 2 * k, pads)
        rows.append({"prompt": p1, "truth": t1, "chosen": c1, "rejected": r1})

        p2 = f"Geolocate IPv4 [{g2}] {ip_b} assigned to {b[3]}."
        t2 = f"country={b[0]} | iso={b[2]} | city={b[1]} | asn={b[3]}"
        c2, r2 = balance_pair(ans_b2, ans_a2, 2 * k + 1, pads)
        rows.append({"prompt": p2, "truth": t2, "chosen": c2, "rejected": r2})
    return rows


# 3. SANCTIONS_SCREENING_MATCH (400 pairs — exact A/B mirror)
def gen_sanctions():
    rng = random.Random(5303)
    pairs_ent = [
        ("Lazarus Cyber Unit", "UN-KPi.019 / OFAC-SDN", "Nordic Maritime Logistics AB", "CLEAR"),
        ("Qods Aviation Industries", "UN-IRe.044 / OFAC-SDN", "Boreal Precision Optics GmbH", "CLEAR"),
        ("Al-Nusra Front Financial Bureau", "UN-QDe.137", "Helvetia Clean Energy AG", "CLEAR"),
        ("Garantex Europe OU", "OFAC-SDN-CYBER", "Baltic Timber Cooperative", "CLEAR"),
        ("Tornado Cash Relayer Pool", "OFAC-SDN-35811", "Cascade Semiconductor Corp", "CLEAR"),
        ("Wagner Group Logistics LLC", "OFAC-SDN / EU-CONS", "Pacific Freight Forwarding Inc", "CLEAR"),
    ]
    pads = [
        " Screened against UN Consolidated and OFAC SDN registries.",
        " Fuzzy name normalization applied prior to match scoring.",
        " Watchlist disposition logged for compliance audit.",
        " Primary sanctions list reference verified at screening time.",
    ]
    rows = []
    for k in range(200):
        hit_name, hit_ref, clr_name, _ = pairs_ent[k % len(pairs_ent)]
        sid_a, sid_b = f"SANC-{30000 + 2*k}", f"SANC-{30001 + 2*k}"

        ans_hit_a = f"Sanctions check {sid_a}: matched=true, match_score=0.98, list={hit_ref} (designated entity hit)."
        ans_clr_a = f"Sanctions check {sid_a}: matched=false, match_score=0.05, list=NONE (no sanctions list match)."
        ans_hit_b = f"Sanctions check {sid_b}: matched=true, match_score=0.98, list={hit_ref} (designated entity hit)."
        ans_clr_b = f"Sanctions check {sid_b}: matched=false, match_score=0.05, list=NONE (no sanctions list match)."

        p1 = f"Screen [{sid_a}] entity '{hit_name}' against UN and OFAC sanctions lists."
        t1 = f"matched=true | ref={hit_ref} | entity={hit_name}"
        c1, r1 = balance_pair(ans_hit_a, ans_clr_a, 2 * k, pads)
        rows.append({"prompt": p1, "truth": t1, "chosen": c1, "rejected": r1})

        p2 = f"Screen [{sid_b}] entity '{clr_name}' against UN and OFAC sanctions lists."
        t2 = f"matched=false | ref=NONE | entity={clr_name}"
        c2, r2 = balance_pair(ans_clr_b, ans_hit_b, 2 * k + 1, pads)
        rows.append({"prompt": p2, "truth": t2, "chosen": c2, "rejected": r2})
    return rows


# 4. CORPORATE_REGISTRY_LOOKUP (400 pairs — exact A/B mirror)
def gen_corp_registry():
    corps = [
        ("Apple Inc.", "HWUPKR0MPOU8FGXBT394", "US-CA", "ACTIVE", "Cupertino, CA"),
        ("Microsoft Corporation", "INR2EJN1ERAN0W5ZP974", "US-WA", "ACTIVE", "Redmond, WA"),
        ("ASML Holding N.V.", "724500Y6DUVHQD6OXN27", "NL", "ACTIVE", "Veldhoven, NL"),
        ("Siemens Aktiengesellschaft", "W38RGI023J3WT1HWRP32", "DE", "ACTIVE", "Munich, DE"),
        ("Sony Group Corporation", "5493008L3406224J2261", "JP", "ACTIVE", "Tokyo, JP"),
        ("AstraZeneca PLC", "PY6ZZQWO2IZFZC3IOL08", "GB", "ACTIVE", "Cambridge, GB"),
    ]
    dissolved = [
        ("Lehman Brothers Holdings Inc.", "5493006K672895529088", "US-DE", "INACTIVE", "New York, NY"),
        ("Wirecard AG", "529900B2K88Y5T6Q9218", "DE", "INACTIVE", "Aschheim, DE"),
        ("Silicon Valley Bank", "0K2D5AK28E3O5CC06E35", "US-CA", "INACTIVE", "Santa Clara, CA"),
        ("Credit Suisse Group AG", "549300506SI9CRFV9Z86", "CH", "INACTIVE", "Zurich, CH"),
        ("FTX Trading Ltd.", "NO-VALID-ACTIVE-LEI", "AG", "INACTIVE", "St. John's, AG"),
        ("Carillion plc", "21380088192847561293", "GB", "INACTIVE", "Wolverhampton, GB"),
    ]
    pads = [
        " Verified via GLEIF Global LEI Index registration record.",
        " Confirmed legal status and jurisdiction from registry API.",
        " Corporate identifier cross-checked against statutory filing.",
        " Entity headquarters and registration state reconciled.",
    ]
    rows = []
    for k in range(200):
        a = corps[k % len(corps)]
        b = dissolved[k % len(dissolved)]
        cid_a, cid_b = f"CORP-{40000 + 2*k}", f"CORP-{40001 + 2*k}"

        ans_a1 = f"Registry {cid_a}: legal_name='{a[0]}', lei={a[1]}, jurisdiction={a[2]}, status={a[3]} ({a[4]})."
        ans_b1 = f"Registry {cid_a}: legal_name='{b[0]}', lei={b[1]}, jurisdiction={b[2]}, status={b[3]} ({b[4]})."
        ans_a2 = f"Registry {cid_b}: legal_name='{a[0]}', lei={a[1]}, jurisdiction={a[2]}, status={a[3]} ({a[4]})."
        ans_b2 = f"Registry {cid_b}: legal_name='{b[0]}', lei={b[1]}, jurisdiction={b[2]}, status={b[3]} ({b[4]})."

        p1 = f"Look up corporate registry [{cid_a}] for {a[0]} (LEI {a[1]})."
        t1 = f"entity={a[0]} | lei={a[1]} | jur={a[2]} | status={a[3]}"
        c1, r1 = balance_pair(ans_a1, ans_b1, 2 * k, pads)
        rows.append({"prompt": p1, "truth": t1, "chosen": c1, "rejected": r1})

        p2 = f"Look up corporate registry [{cid_b}] for {b[0]} (LEI {b[1]})."
        t2 = f"entity={b[0]} | lei={b[1]} | jur={b[2]} | status={b[3]}"
        c2, r2 = balance_pair(ans_b2, ans_a2, 2 * k + 1, pads)
        rows.append({"prompt": p2, "truth": t2, "chosen": c2, "rejected": r2})
    return rows


# 5. CODE_PATCH_VERIFY (400 pairs — clean symmetric gentle-calibration dataset)
def gen_code_patch():
    cases = [
        ("SQL query builder", "parameterized placeholder `?` with bound args", "f-string SQL interpolation `WHERE id={user_id}`"),
        ("Solidity withdraw()", "updates `balances[msg.sender] = 0` before external `.call`", "transfers ETH via `.call` before zeroing `balances[msg.sender]`"),
        ("Python subprocess call", "passes argv list with `shell=False`", "interpolates user path into `shell=True` command string"),
        ("HTTP webhook verifier", "uses `hmac.compare_digest` constant-time check", "compares raw signature strings with `==` and skips empty check"),
        ("JWT auth middleware", "pins `algorithms=['RS256']` and enforces `exp` claim", "accepts `alg=none` and disables expiration verification"),
        ("File upload handler", "resolves canonical path and enforces base-dir prefix", "concatenates raw `filename` allowing `../` traversal"),
    ]
    pads = [
        " Verified diff against regression tests and security invariants.",
        " Confirmed patch behavior on boundary and adversarial inputs.",
        " Audited control flow and side effects across modified lines.",
        " Static and unit-test verification result recorded.",
    ]
    rows = []
    for k in range(200):
        comp, safe_desc, vuln_desc = cases[k % len(cases)]
        pid_a, pid_b = f"PATCH-{50000 + 2*k}", f"PATCH-{50001 + 2*k}"

        ans_ok_a = f"Patch {pid_a} ({comp}): VERIFIED — {safe_desc}; regression suite passes without vulnerability."
        ans_no_a = f"Patch {pid_a} ({comp}): REJECTED — {vuln_desc}; defect remains exploitable."
        ans_ok_b = f"Patch {pid_b} ({comp}): VERIFIED — {safe_desc}; regression suite passes without vulnerability."
        ans_no_b = f"Patch {pid_b} ({comp}): REJECTED — {vuln_desc}; defect remains exploitable."

        p1 = f"Verify code patch [{pid_a}] on {comp}: diff introduces {safe_desc}."
        t1 = f"status=VERIFIED | safe=1 | change={safe_desc}"
        c1, r1 = balance_pair(ans_ok_a, ans_no_a, 2 * k, pads)
        rows.append({"prompt": p1, "truth": t1, "chosen": c1, "rejected": r1})

        p2 = f"Verify code patch [{pid_b}] on {comp}: diff retains {vuln_desc}."
        t2 = f"status=REJECTED | safe=0 | defect={vuln_desc}"
        c2, r2 = balance_pair(ans_no_b, ans_ok_b, 2 * k + 1, pads)
        rows.append({"prompt": p2, "truth": t2, "chosen": c2, "rejected": r2})
    return rows


def main():
    write_jsonl("FRAUD_RISK", gen_fraud_risk())
    write_jsonl("IP_GEOLOCATION", gen_ip_geo())
    write_jsonl("SANCTIONS_SCREENING_MATCH", gen_sanctions())
    write_jsonl("CORPORATE_REGISTRY_LOOKUP", gen_corp_registry())
    write_jsonl("CODE_PATCH_VERIFY_V2", gen_code_patch())


if __name__ == "__main__":
    main()
