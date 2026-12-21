#!/usr/bin/env python3
"""
Build 4 symmetric, shortcut-free, realistic natural-language + JSON training datasets
for 4 ZERO-CHAMPION, ZERO-PENDING Track 02 judgment families (Wave 3 — Gentle Calibration):
  1. PORT_SCAN_AUDIT          (no champion, 0 pending, 8 submitters)
  2. FARE_RULE_VERIFY         (no champion, 0 pending, 4 submitters)
  3. WEATHER_FORECAST_VERIFY  (no champion, 0 pending, 15 submitters)
  4. EVENT_OUTCOME_RESOLUTION (no champion, 0 pending, 12 submitters)

Designed for gentle low-LR LoRA calibration (rank=4, alpha=8, lr=2e-5, epochs=1) that preserves
MiniCheck-DeBERTa-v3-Large's strong zero-shot fact-verification representations while sharpening
domain-specific factual/numerical/policy verification accuracy.
"""
import json
import os
import random

OUT_DIR = os.environ.get("TELEGRAPH_TRACK2_DATA_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "data"))
os.makedirs(OUT_DIR, exist_ok=True)


def write_jsonl(intent, rows):
    path = os.path.join(OUT_DIR, f"{intent}.jsonl")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    cl = sum(1 for r in rows if len(r["chosen"]) > len(r["rejected"]))
    print(f"Wrote {intent:28s}: {len(rows):4d} rows | chosen_longer={cl}/{len(rows)} ({cl/len(rows):.2%})")


def balance_pair(c_base, r_base, idx, pads):
    want_c = (idx % 2 == 0)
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


# ---------------------------------------------------------------------------
# 1. PORT_SCAN_AUDIT (400 pairs — exact A/B symmetry)
# ---------------------------------------------------------------------------
def build_port_scan():
    rng = random.Random(202612215)
    hosts = [
        ("edge-gw-01.corp.example", "198.51.100.14"),
        ("api-prod-eu.example.net", "203.0.113.42"),
        ("db-replica-02.internal", "192.0.2.88"),
        ("mail-relay.acme.example", "198.51.100.77"),
        ("bastion-usw2.example.org", "203.0.113.91"),
        ("k8s-ingress.example.io", "192.0.2.210"),
        ("vpn-hub-03.example.com", "198.51.100.129"),
        ("cache-node-04.example.net", "203.0.113.15"),
    ]
    # Pairs of (open_ports_A, open_ports_B) with exact symmetry
    port_sets = [
        ([443], "HTTPS only (443/tcp open; 22, 80, 3306 closed)", [22, 80, 443, 3306], "SSH (22), HTTP (80), HTTPS (443), and exposed MySQL (3306/tcp) open"),
        ([22, 443], "SSH (22/tcp) and HTTPS (443/tcp) open; Redis 6379 filtered", [22, 443, 6379], "SSH (22), HTTPS (443), and unauthenticated Redis (6379/tcp) open"),
        ([80, 443], "Web ports 80/tcp and 443/tcp open; RDP 3389 closed", [80, 443, 3389], "Web ports 80/443 plus public RDP (3389/tcp) open"),
        ([25, 465, 587], "SMTP relay ports 25, 465, 587 open; SMB 445 filtered", [25, 445, 587], "SMTP 25/587 plus exposed SMB (445/tcp) open"),
        ([443, 8443], "TLS endpoints 443 and 8443 open; PostgreSQL 5432 closed", [443, 5432, 8443], "TLS 443/8443 plus exposed PostgreSQL (5432/tcp) open"),
        ([53, 443], "DNS (53) and HTTPS (443) open; Telnet 23 closed", [23, 53, 443], "DNS (53), HTTPS (443), and legacy Telnet (23/tcp) open"),
    ]
    pads = [
        " TCP SYN scan completed with banner fingerprinting verified.",
        " Firewall policy compliance checked against approved exposure list.",
        " Socket reachability confirmed across scanned port range.",
        " Audit snapshot recorded for network security review.",
    ]

    rows = []
    for i in range(400):
        host, ip = hosts[(i // 2) % len(hosts)]
        ports_a, desc_a, ports_b, desc_b = port_sets[(i // 2) % len(port_sets)]
        aid = f"SCAN-{5000 + i}"
        if i % 2 == 0:
            obs_ports, obs_desc, verdict_ok, alt_ports, alt_desc, verdict_bad = ports_a, desc_a, "compliant", ports_b, desc_b, "exposed_risk"
        else:
            obs_ports, obs_desc, verdict_ok, alt_ports, alt_desc, verdict_bad = ports_b, desc_b, "exposed_risk", ports_a, desc_a, "compliant"

        prompt = f"Audit [{aid}] TCP port exposure for {host} ({ip}). Authorized ports: {ports_a}. Observed open ports: {obs_ports}."
        truth = f"Host {host} ({ip}) shows {obs_desc}; compliance verdict is {verdict_ok}."
        c_base = f"Port audit {aid} on {host} ({ip}): open_ports={obs_ports} ({obs_desc}); verdict={verdict_ok}."
        r_base = f"Port audit {aid} on {host} ({ip}): open_ports={alt_ports} ({alt_desc}); verdict={verdict_bad}."
        chosen, rejected = balance_pair(c_base, r_base, i // 2, pads)
        rows.append({"prompt": prompt, "truth": truth, "chosen": chosen, "rejected": rejected})
    write_jsonl("PORT_SCAN_AUDIT", rows)


# ---------------------------------------------------------------------------
# 2. FARE_RULE_VERIFY (400 pairs — exact A/B symmetry)
# ---------------------------------------------------------------------------
def build_fare_rule():
    airlines = ["Delta", "United", "Lufthansa", "ANA", "Singapore Airlines", "British Airways", "Air France", "Qantas"]
    routes = ["JFK-LHR", "SFO-NRT", "LAX-CDG", "ORD-FRA", "SIN-SYD", "LHR-HND", "BOS-AMS", "SEA-ICN"]
    fare_pairs = [
        ("Basic Economy (E)", "non-refundable after 24h, changes not permitted, 0 free checked bags", "not_allowed",
         "Flexible Economy (Y)", "fully refundable with $0 change fee and 2 checked bags included", "allowed"),
        ("Standard Economy (V)", "changes allowed for $150 fee plus fare difference; travel credit only on cancel", "fee_applies",
         "Business Flex (J)", "free unlimited changes and full cash refund before departure", "free_change"),
        ("Restricted Premium (N)", "no same-day standby and $200 cancellation penalty", "fee_applies",
         "Unrestricted First (F)", "complimentary same-day standby and penalty-free cancellation", "free_change"),
        ("Light Tariff (K)", "carry-on only; checked luggage costs $75 each way and ticket is non-transferable", "not_allowed",
         "Comfort Plus Flex (W)", "first checked bag free and refundable to original payment method", "allowed"),
    ]
    pads = [
        " Checked against published carrier tariff conditions and fare basis code.",
        " Verified cancellation, rebooking, and baggage allowance clauses.",
        " Applicable prior to scheduled flight departure time.",
        " Fare rule summary reflects ticketed cabin restrictions.",
    ]

    rows = []
    for i in range(400):
        air = airlines[(i // 2) % len(airlines)]
        rt = routes[((i // 2) * 3) % len(routes)]
        fb_a, rule_a, st_a, fb_b, rule_b, st_b = fare_pairs[(i // 2) % len(fare_pairs)]
        fid = f"FARE-{6000 + i}"
        if i % 2 == 0:
            fb, rule, st_ok, fb_w, rule_w, st_bad = fb_a, rule_a, st_a, fb_b, rule_b, st_b
        else:
            fb, rule, st_ok, fb_w, rule_w, st_bad = fb_b, rule_b, st_b, fb_a, rule_a, st_a

        prompt = f"Verify fare rules [{fid}] for {air} {rt} ticket booked in {fb}: are penalty-free refunds and changes permitted?"
        truth = f"Under {air} {fb} rules on {rt}: {rule} (status: {st_ok})."
        c_base = f"Fare check {fid} ({air} {rt}, {fb}): status={st_ok}; terms: {rule}."
        r_base = f"Fare check {fid} ({air} {rt}, {fb}): status={st_bad}; terms: {rule_w}."
        chosen, rejected = balance_pair(c_base, r_base, i // 2, pads)
        rows.append({"prompt": prompt, "truth": truth, "chosen": chosen, "rejected": rejected})
    write_jsonl("FARE_RULE_VERIFY", rows)


# ---------------------------------------------------------------------------
# 3. WEATHER_FORECAST_VERIFY (400 pairs — exact A/B symmetry)
# ---------------------------------------------------------------------------
def build_weather_verify():
    rng = random.Random(202612216)
    cities = [
        "Tokyo", "London", "New York", "Paris", "Berlin", "Singapore", "Sydney", "Seoul",
        "Toronto", "Chicago", "Zurich", "Amsterdam", "Taipei", "Madrid", "Boston", "Seattle",
    ]
    pads = [
        " Verified against daily station and ERA5 reanalysis observations.",
        " Evaluated forecast temperature error within standard 2.0C tolerance.",
        " Precipitation total checked against recorded 24-hour gauge readings.",
        " Forecast skill assessment logged for historical audit.",
    ]

    rows = []
    for i in range(400):
        city = cities[(i // 2) % len(cities)]
        day = f"2026-11-{(i % 28) + 1:02d}"
        wid = f"WX-{7000 + i}"
        if i % 2 == 0:
            fcst = round(rng.uniform(4.0, 30.0), 1)
            obs_ok = round(fcst + rng.uniform(-1.2, 1.2), 1)
            obs_bad = round(fcst + rng.choice([-6.5, -5.2, 5.4, 6.8]), 1)
            prec_ok = round(rng.uniform(0.0, 0.4), 1)
            prec_bad = round(rng.uniform(12.0, 28.0), 1)
            cached = (fcst, obs_ok, obs_bad, prec_ok, prec_bad)
            # Even: forecast VERIFIED
            err = round(obs_ok - fcst, 1)
            prompt = f"Verify forecast [{wid}] for {city} on {day}: predicted high {fcst}C and dry; observed ERA5 high {obs_ok}C, precip {prec_ok} mm."
            truth = f"Forecast verified for {city} on {day}: observed {obs_ok}C is within {abs(err):.1f}C of predicted {fcst}C with {prec_ok} mm rain."
            c_base = f"Verification {wid} ({city}, {day}): verdict=verified, observed_high={obs_ok}C (error {err:+.1f}C), precip={prec_ok} mm."
            r_base = f"Verification {wid} ({city}, {day}): verdict=inaccurate, observed_high={obs_bad}C (error {obs_bad - fcst:+.1f}C), precip={prec_bad} mm."
        else:
            fcst, obs_ok, obs_bad, prec_ok, prec_bad = cached
            # Odd: forecast INACCURATE
            err = round(obs_bad - fcst, 1)
            prompt = f"Verify forecast [{wid}] for {city} on {day}: predicted high {fcst}C and dry; observed ERA5 high {obs_bad}C, precip {prec_bad} mm."
            truth = f"Forecast inaccurate for {city} on {day}: observed {obs_bad}C missed predicted {fcst}C by {abs(err):.1f}C with {prec_bad} mm rain."
            c_base = f"Verification {wid} ({city}, {day}): verdict=inaccurate, observed_high={obs_bad}C (error {err:+.1f}C), precip={prec_bad} mm."
            r_base = f"Verification {wid} ({city}, {day}): verdict=verified, observed_high={obs_ok}C (error {obs_ok - fcst:+.1f}C), precip={prec_ok} mm."
        chosen, rejected = balance_pair(c_base, r_base, i // 2, pads)
        rows.append({"prompt": prompt, "truth": truth, "chosen": chosen, "rejected": rejected})
    write_jsonl("WEATHER_FORECAST_VERIFY", rows)


# ---------------------------------------------------------------------------
# 4. EVENT_OUTCOME_RESOLUTION (400 pairs — exact YES/NO outcome symmetry)
# ---------------------------------------------------------------------------
def build_event_resolution():
    events = [
        ("Federal Reserve FOMC rate cut >= 25 bps at Q4 meeting", "Federal Reserve FOMC statement", "cut target range by 25 bps", "held target range unchanged"),
        ("Ethereum Pectra mainnet fork activates before cutoff block", "Ethereum consensus client release & block explorer", "activated cleanly before cutoff epoch", "was delayed past the cutoff epoch"),
        ("US CPI YoY print comes in strictly below 2.5%", "Bureau of Labor Statistics CPI release", "reported headline CPI at 2.3% YoY", "reported headline CPI at 2.9% YoY"),
        ("Bitcoin daily close exceeds $100,000 UTC on settlement date", "Coinbase/CME daily settlement index", "closed at $104,250 UTC", "closed at $91,840 UTC"),
        ("UEFA Champions League final ends within 90 minutes regulation", "Official UEFA match report", "finished 2-1 in 90 minutes", "went to extra time and penalties"),
        ("FDA grants full approval to candidate drug prior to PDUFA date", "FDA CDER approval database", "issued full approval ahead of PDUFA", "issued a Complete Response Letter deferring approval"),
        ("SpaceX orbital launch completes booster landing on schedule", "FAA/SpaceX mission webcast & telemetry", "completed nominal booster recovery", "scrubbed launch past the resolution window"),
        ("ECB deposit facility rate reduced at governing council meeting", "European Central Bank press release", "lowered deposit rate by 25 bps", "maintained deposit rate without change"),
    ]
    pads = [
        " Resolution verified against designated authoritative primary source.",
        " Settlement criteria evaluated strictly on UTC deadline cutoff.",
        " Evidence timestamped and checked for ambiguity or dispute clauses.",
        " Market outcome recorded per official resolution rubric.",
    ]

    rows = []
    for i in range(400):
        ev_title, src, yes_ev, no_ev = events[(i // 2) % len(events)]
        eid = f"MKT-{8000 + i}"
        if i % 2 == 0:
            outcome_ok, ev_ok, outcome_bad, ev_bad = "YES", yes_ev, "NO", no_ev
        else:
            outcome_ok, ev_ok, outcome_bad, ev_bad = "NO", no_ev, "YES", yes_ev

        prompt = f"Resolve market [{eid}]: \"{ev_title}\". Official record from {src}: {ev_ok}."
        truth = f"Market {eid} resolves {outcome_ok} based on {src}, which confirmed it {ev_ok}."
        c_base = f"Market {eid} resolution: outcome={outcome_ok}; primary source ({src}) confirmed: {ev_ok}."
        r_base = f"Market {eid} resolution: outcome={outcome_bad}; primary source ({src}) confirmed: {ev_bad}."
        chosen, rejected = balance_pair(c_base, r_base, i // 2, pads)
        rows.append({"prompt": prompt, "truth": truth, "chosen": chosen, "rejected": rejected})
    write_jsonl("EVENT_OUTCOME_RESOLUTION", rows)


if __name__ == "__main__":
    build_port_scan()
    build_fare_rule()
    build_weather_verify()
    build_event_resolution()
    print("\nALL 4 GENTLE WAVE-3 TRACK 02 DATASETS GENERATED!")
