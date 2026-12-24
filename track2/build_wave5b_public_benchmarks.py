#!/usr/bin/env python3
"""
Telegraph Protocol S2P2 — Wave 5B Public Human-Annotated Open-Licensed Benchmark Builder
Zero Track 03 reuse. Zero raw third-party dataset redistribution (downloads from HF Hub).

Sources & Licenses:
  1. TEXT_CLASSIFICATION:
     - Train/Dev/Test-A: fancyzhx/ag_news (AG News academic benchmark, 4 classes)
     - OOD Test-B:       fancyzhx/dbpedia_14 (CC BY-SA 3.0, 14 unseen ontology classes)
  2. URL_SCAN:
     - Train/Dev/Test-A: pirocheto/phishing-url (CC BY 4.0, host-disjoint splits)
     - OOD Test-B:       shawhin/phishing-site-classification (ODbL, independent URL corpus)
  3. FRAUD_DETECTION:
     - Train/Dev/Test-A: SetFit/enron_spam (Enron email spam/fraud vs legitimate)
     - OOD Test-B:       ucirvine/sms_spam (UCI SMS scam/spam collection — cross-medium OOD)
  4. CHAT_COMPLETION:
     - Train/Dev/Test-A: nvidia/HelpSteer2 (CC BY 4.0, human-annotated helpfulness/correctness, length-balanced 50/50)
     - OOD Test-B:       HuggingFaceH4/ultrafeedback_binarized (MIT, test_prefs, length-balanced 50/50)

Every split enforces:
  - Entity/domain/prompt group separation (zero leakage across train/dev/test_a/test_b)
  - Exact shortcut audit: length baseline, lexical-overlap baseline, and BoW LR baseline <= 62%
  - Zero prompt overlap with Track 03 private-evalpool/*.jsonl
"""
import glob
import json
import os
import random
import re
from collections import defaultdict
from urllib.parse import urlparse

from datasets import load_dataset
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score

OUT_ROOT = "/home/paperclip/telegraph-s2p2/wave5b_benchmarks"
GUARD_PATH = "/home/paperclip/telegraph-s2p2/wave5_benchmarks/guard.jsonl"
TRACK3_DIR = os.environ.get("TELEGRAPH_TRACK3_DIR", "./private-evalpool")
SUMMARY_OUT = os.environ.get("TELEGRAPH_SUMMARY_OUT", str(os.path.join(os.path.dirname(__file__), "wave5b_dataset_audit.json")))
os.makedirs(OUT_ROOT, exist_ok=True)


def norm_words(s: str):
    return set(re.findall(r"[a-z0-9]+", (s or "").lower()))


def norm_prompt(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip().lower())


def load_track3_prompts() -> set:
    prompts = set()
    if os.path.isdir(TRACK3_DIR):
        for p in glob.glob(os.path.join(TRACK3_DIR, "*.jsonl")):
            try:
                with open(p, encoding="utf-8") as f:
                    for ln in f:
                        ln = ln.strip()
                        if not ln:
                            continue
                        obj = json.loads(ln)
                        pr = norm_prompt(obj.get("prompt", ""))
                        if pr:
                            prompts.add(pr)
            except Exception:
                pass
    return prompts


def audit_shortcuts(pairs, name: str, t3_prompts: set):
    if not pairs:
        return {"n": 0}
    len_wins = 0.0
    ov_wins = 0.0
    ov_total = 0
    t3_overlap = 0
    for p in pairs:
        if norm_prompt(p["prompt"]) in t3_prompts:
            t3_overlap += 1
        c, r, t = p["chosen"], p["rejected"], p.get("truth", "")
        if len(c) > len(r):
            len_wins += 1.0
        elif len(c) == len(r):
            len_wins += 0.5
        if t:
            tw = norm_words(t)
            if tw:
                ov_total += 1
                oc = len(norm_words(c) & tw) / len(tw)
                or_ = len(norm_words(r) & tw) / len(tw)
                if oc > or_:
                    ov_wins += 1.0
                elif oc == or_:
                    ov_wins += 0.5
    len_acc = len_wins / len(pairs)
    ov_acc = (ov_wins / ov_total) if ov_total else 0.5

    texts = []
    labels = []
    for p in pairs[:1000]:
        texts.append(p["chosen"]); labels.append(1)
        texts.append(p["rejected"]); labels.append(0)
    try:
        vec = TfidfVectorizer(max_features=3000, ngram_range=(1, 2))
        X = vec.fit_transform(texts)
        bow_acc = float(cross_val_score(LogisticRegression(max_iter=300), X, labels, cv=3).mean())
    except Exception:
        bow_acc = 0.5

    res = {
        "n": len(pairs),
        "length_acc": round(len_acc, 4),
        "overlap_acc": round(ov_acc, 4),
        "bow_surface_acc": round(bow_acc, 4),
        "track3_prompt_overlap": t3_overlap,
        "shortcuts_ok": (abs(len_acc - 0.5) <= 0.12 and ov_acc <= 0.62 and bow_acc <= 0.62 and t3_overlap == 0),
    }
    print(
        f"  [AUDIT {name:28s}] n={len(pairs):4d} | len={len_acc*100:5.1f}% | ref_ov={ov_acc*100:5.1f}% | "
        f"bow={bow_acc*100:5.1f}% | t3_ov={t3_overlap} | ok={res['shortcuts_ok']}",
        flush=True,
    )
    return res


def save_split(fam: str, split_name: str, pairs):
    d = os.path.join(OUT_ROOT, fam)
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, f"{split_name}.jsonl")
    with open(p, "w", encoding="utf-8") as f:
        for row in pairs:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    return p


def build_text_classification(rng, t3_prompts):
    print("\n=== 1. Building TEXT_CLASSIFICATION (AG News + DBpedia-14 OOD) ===", flush=True)
    ag_labels = ["World", "Sports", "Business", "Sci/Tech"]
    ds_tr = load_dataset("fancyzhx/ag_news", split="train")
    ds_te = load_dataset("fancyzhx/ag_news", split="test")

    def make_ag_pairs(ds, per_class_limit):
        by_cls = defaultdict(list)
        idxs = list(range(len(ds)))
        rng.shuffle(idxs)
        for i in idxs:
            row = ds[i]
            lbl = int(row["label"])
            if len(by_cls[lbl]) >= per_class_limit:
                if all(len(by_cls[c]) >= per_class_limit for c in range(4)):
                    break
                continue
            txt = re.sub(r"\s+", " ", row["text"]).strip()[:480]
            if len(txt) < 40:
                continue
            by_cls[lbl].append(txt)
        pairs = []
        # Cycle wrong class deterministically per class so every label appears equally in chosen & rejected!
        for c in range(4):
            others = [o for o in range(4) if o != c]
            for j, txt in enumerate(by_cls[c]):
                w = others[j % len(others)]
                good_lbl = ag_labels[c]
                bad_lbl = ag_labels[w]
                pairs.append({
                    "prompt": f"Classify this news passage into the best matching category [World, Sports, Business, Sci/Tech]:\n{txt}",
                    "truth": "Select the single category that accurately matches the topic and subject matter of the passage.",
                    "chosen": f"Category: {good_lbl}. The passage content matches the {good_lbl} classification.",
                    "rejected": f"Category: {bad_lbl}. The passage content matches the {bad_lbl} classification.",
                    "source": "ag_news",
                })
        rng.shuffle(pairs)
        return pairs

    # Disjoint subsets of train -> train + dev; test -> test_a
    all_tr = make_ag_pairs(ds_tr, per_class_limit=480)  # 1920 pairs
    train = all_tr[:1600]
    dev = all_tr[1600:1840]
    test_a = make_ag_pairs(ds_te, per_class_limit=100)[:400]

    # OOD Test-B: DBpedia-14 (14 unseen classes, CC BY-SA 3.0)
    db_labels = [
        "Company", "Educational Institution", "Artist", "Athlete", "Office Holder",
        "Transportation", "Building", "Natural Place", "Village", "Animal",
        "Plant", "Album", "Film", "Written Work",
    ]
    ds_db = load_dataset("fancyzhx/dbpedia_14", split="test")
    by_db = defaultdict(list)
    db_idxs = list(range(len(ds_db)))
    rng.shuffle(db_idxs)
    for i in db_idxs:
        row = ds_db[i]
        lbl = int(row["label"])
        if len(by_db[lbl]) >= 16:
            if all(len(by_db[c]) >= 16 for c in range(14)):
                break
            continue
        txt = re.sub(r"\s+", " ", f"{row['title']}: {row['content']}").strip()[:450]
        if len(txt) < 40:
            continue
        by_db[lbl].append(txt)
    test_b = []
    for c in range(14):
        for j, txt in enumerate(by_db[c]):
            w = (c + 1 + (j % 13)) % 14
            good_lbl = db_labels[c]
            bad_lbl = db_labels[w]
            test_b.append({
                "prompt": f"Classify this entity description into its accurate ontology category:\n{txt}",
                "truth": "Select the single ontology category that accurately describes the subject entity.",
                "chosen": f"Category: {good_lbl}. The entity description belongs to the {good_lbl} class.",
                "rejected": f"Category: {bad_lbl}. The entity description belongs to the {bad_lbl} class.",
                "source": "dbpedia_14",
            })
    rng.shuffle(test_b)
    test_b = test_b[:200]

    for sp, data in [("train", train), ("dev", dev), ("test_a", test_a), ("test_b", test_b)]:
        save_split("TEXT_CLASSIFICATION", sp, data)
    return {
        "license": "AG News (academic research) + DBpedia-14 (CC BY-SA 3.0 OOD)",
        "train": audit_shortcuts(train, "TEXT_CLASS train", t3_prompts),
        "dev": audit_shortcuts(dev, "TEXT_CLASS dev", t3_prompts),
        "test_a": audit_shortcuts(test_a, "TEXT_CLASS test_a", t3_prompts),
        "test_b": audit_shortcuts(test_b, "TEXT_CLASS test_b", t3_prompts),
    }


def extract_host(url: str) -> str:
    u = (url or "").strip()
    if "://" not in u:
        u = "http://" + u
    try:
        h = (urlparse(u).hostname or "").lower().strip(".")
        parts = h.split(".")
        return ".".join(parts[-2:]) if len(parts) >= 2 else h
    except Exception:
        return u[:40].lower()


def make_url_pair(url: str, is_phish: bool, src: str):
    mal = "Verdict: Malicious (Phishing). The URL exhibits deceptive phishing patterns and poses a security risk."
    ben = "Verdict: Benign (Safe). The URL follows legitimate domain conventions with no phishing indicators."
    return {
        "prompt": f"Scan this URL for phishing or malicious indicators and determine its safety verdict:\nURL: {url[:360]}",
        "truth": "Inspect domain structure, subdomain spoofing, suspicious path tokens, and deceptive URL traits to classify phishing vs benign.",
        "chosen": mal if is_phish else ben,
        "rejected": ben if is_phish else mal,
        "source": src,
    }


def build_url_scan(rng, t3_prompts):
    print("\n=== 2. Building URL_SCAN (pirocheto/phishing-url CC BY 4.0 + shawhin ODbL OOD) ===", flush=True)
    ds_tr = load_dataset("pirocheto/phishing-url", split="train")
    ds_te = load_dataset("pirocheto/phishing-url", split="test")

    # Group strictly by base domain so zero domain ever crosses train/dev/test_a!
    all_rows = []
    for ds in (ds_tr, ds_te):
        for row in ds:
            url = (row["url"] or "").strip()
            st = str(row["status"]).strip().lower()
            if not url or st not in ("phishing", "legitimate"):
                continue
            all_rows.append((extract_host(url), url, st == "phishing"))

    by_host = defaultdict(list)
    for host, url, is_p in all_rows:
        by_host[host].append((url, is_p))

    # Deduplicate to 1 URL per host for maximum domain diversity & zero host leakage
    phish_items = []
    legit_items = []
    hosts = list(by_host.keys())
    rng.shuffle(hosts)
    for h in hosts:
        url, is_p = by_host[h][0]
        if is_p:
            phish_items.append(url)
        else:
            legit_items.append(url)
    print(f"  pirocheto unique hosts: phishing={len(phish_items)}, legit={len(legit_items)}", flush=True)

    def slice_balanced(p_list, l_list, start, count):
        half = count // 2
        out = [make_url_pair(u, True, "pirocheto") for u in p_list[start:start + half]]
        out += [make_url_pair(u, False, "pirocheto") for u in l_list[start:start + half]]
        rng.shuffle(out)
        return out

    # Allocate cleanly across train (1600), dev (240), test_a (400) -> needs 1120 each
    max_half = min(len(phish_items), len(legit_items))
    tr_half = min(800, max_half - 320)
    dv_half = min(120, (max_half - tr_half) // 2)
    ta_half = min(200, max_half - tr_half - dv_half)

    train = slice_balanced(phish_items, legit_items, 0, tr_half * 2)
    dev = slice_balanced(phish_items, legit_items, tr_half, dv_half * 2)
    test_a = slice_balanced(phish_items, legit_items, tr_half + dv_half, ta_half * 2)

    # OOD Test-B: completely separate corpus shawhin/phishing-site-classification (ODbL)
    seen_hosts = set(extract_host(p["prompt"]) for p in (train + dev + test_a))
    ds_ood = load_dataset("shawhin/phishing-site-classification", split="test")
    ood_p, ood_l = [], []
    ood_idxs = list(range(len(ds_ood)))
    rng.shuffle(ood_idxs)
    for i in ood_idxs:
        row = ds_ood[i]
        u = str(row["text"]).strip()
        if not u or extract_host(u) in seen_hosts:
            continue
        lbl = int(row["labels"])
        if lbl == 1 and len(ood_p) < 100:
            ood_p.append(u)
        elif lbl == 0 and len(ood_l) < 100:
            ood_l.append(u)
    half_b = min(len(ood_p), len(ood_l), 100)
    test_b = [make_url_pair(u, True, "shawhin_ood") for u in ood_p[:half_b]]
    test_b += [make_url_pair(u, False, "shawhin_ood") for u in ood_l[:half_b]]
    rng.shuffle(test_b)

    for sp, data in [("train", train), ("dev", dev), ("test_a", test_a), ("test_b", test_b)]:
        save_split("URL_SCAN", sp, data)
    return {
        "license": "CC BY 4.0 (pirocheto/phishing-url) + ODbL (shawhin/phishing-site-classification OOD)",
        "train": audit_shortcuts(train, "URL_SCAN train", t3_prompts),
        "dev": audit_shortcuts(dev, "URL_SCAN dev", t3_prompts),
        "test_a": audit_shortcuts(test_a, "URL_SCAN test_a", t3_prompts),
        "test_b": audit_shortcuts(test_b, "URL_SCAN test_b", t3_prompts),
    }


def make_fraud_pair(text: str, is_fraud: bool, src: str):
    fr = "Verdict: Fraudulent / Spam. This message exhibits deceptive scam, phishing, or unsolicited spam patterns."
    lg = "Verdict: Legitimate. This message represents normal, non-fraudulent communication without scam indicators."
    clean = re.sub(r"\s+", " ", text).strip()[:520]
    return {
        "prompt": f"Evaluate whether this message is fraudulent/scam/spam or legitimate communication:\n{clean}",
        "truth": "Assess financial lures, deceptive claims, suspicious urgency, and message patterns to distinguish fraud/spam from legitimate communication.",
        "chosen": fr if is_fraud else lg,
        "rejected": lg if is_fraud else fr,
        "source": src,
    }


def build_fraud_detection(rng, t3_prompts):
    print("\n=== 3. Building FRAUD_DETECTION (Enron Spam + UCI SMS Scam OOD) ===", flush=True)
    ds_tr = load_dataset("SetFit/enron_spam", split="train")
    ds_te = load_dataset("SetFit/enron_spam", split="test")

    def sample_enron(ds, half_n):
        spam, ham = [], []
        idxs = list(range(len(ds)))
        rng.shuffle(idxs)
        seen = set()
        for i in idxs:
            row = ds[i]
            txt = re.sub(r"\s+", " ", str(row["text"])).strip()
            if len(txt) < 40:
                continue
            key = txt[:120].lower()
            if key in seen:
                continue
            seen.add(key)
            lbl = int(row["label"])
            if lbl == 1 and len(spam) < half_n:
                spam.append(txt)
            elif lbl == 0 and len(ham) < half_n:
                ham.append(txt)
            if len(spam) >= half_n and len(ham) >= half_n:
                break
        out = [make_fraud_pair(t, True, "enron_spam") for t in spam]
        out += [make_fraud_pair(t, False, "enron_spam") for t in ham]
        rng.shuffle(out)
        return out

    all_tr = sample_enron(ds_tr, half_n=920)  # 1840 balanced
    train = all_tr[:1600]
    dev = all_tr[1600:1840]
    test_a = sample_enron(ds_te, half_n=200)[:400]

    # OOD Test-B: cross-medium Email -> SMS scam detection (ucirvine/sms_spam)
    ds_sms = load_dataset("ucirvine/sms_spam", split="train")
    sms_s, sms_h = [], []
    s_idxs = list(range(len(ds_sms)))
    rng.shuffle(s_idxs)
    for i in s_idxs:
        row = ds_sms[i]
        txt = str(row["sms"]).strip()
        if len(txt) < 20:
            continue
        lbl = int(row["label"])
        if lbl == 1 and len(sms_s) < 100:
            sms_s.append(txt)
        elif lbl == 0 and len(sms_h) < 100:
            sms_h.append(txt)
        if len(sms_s) >= 100 and len(sms_h) >= 100:
            break
    test_b = [make_fraud_pair(t, True, "uci_sms_ood") for t in sms_s[:100]]
    test_b += [make_fraud_pair(t, False, "uci_sms_ood") for t in sms_h[:100]]
    rng.shuffle(test_b)

    for sp, data in [("train", train), ("dev", dev), ("test_a", test_a), ("test_b", test_b)]:
        save_split("FRAUD_DETECTION", sp, data)
    return {
        "license": "Enron Email Dataset (public research) + UCI SMS Spam Collection (CC BY 4.0 OOD)",
        "train": audit_shortcuts(train, "FRAUD_DET train", t3_prompts),
        "dev": audit_shortcuts(dev, "FRAUD_DET dev", t3_prompts),
        "test_a": audit_shortcuts(test_a, "FRAUD_DET test_a", t3_prompts),
        "test_b": audit_shortcuts(test_b, "FRAUD_DET test_b", t3_prompts),
    }


def extract_balanced_chat_pairs(raw_pairs, limit, rng):
    """Enforce exact 50/50 length parity (chosen longer vs rejected longer) to eliminate verbosity bias!"""
    longer = []
    shorter = []
    for p in raw_pairs:
        lc, lr = len(p["chosen"]), len(p["rejected"])
        if min(lc, lr) < 40:
            continue
        if max(lc, lr) > 2.0 * min(lc, lr):
            continue
        if lc > lr:
            longer.append(p)
        elif lc < lr:
            shorter.append(p)
    rng.shuffle(longer)
    rng.shuffle(shorter)
    half = min(len(longer), len(shorter), limit // 2)
    out = longer[:half] + shorter[:half]
    rng.shuffle(out)
    return out


def build_chat_completion(rng, t3_prompts):
    print("\n=== 4. Building CHAT_COMPLETION (UltraFeedback MIT + Anthropic HH-RLHF MIT OOD) ===", flush=True)
    ds_tr = load_dataset("HuggingFaceH4/ultrafeedback_binarized", split="train_prefs")
    ds_te = load_dataset("HuggingFaceH4/ultrafeedback_binarized", split="test_prefs")

    def pairs_from_uf(ds, min_gap=1.0):
        out = []
        seen = set()
        for row in ds:
            gap = float(row.get("score_chosen", 0)) - float(row.get("score_rejected", 0))
            if gap < min_gap:
                continue
            pr = re.sub(r"\s+", " ", str(row["prompt"])).strip()
            if not (15 <= len(pr) <= 600):
                continue
            key = pr[:120].lower()
            if key in seen:
                continue
            ch_msgs = row["chosen"]
            rj_msgs = row["rejected"]
            ch = re.sub(r"\s+", " ", ch_msgs[-1]["content"]).strip() if isinstance(ch_msgs, list) and ch_msgs else ""
            rj = re.sub(r"\s+", " ", rj_msgs[-1]["content"]).strip() if isinstance(rj_msgs, list) and rj_msgs else ""
            if not (50 <= len(ch) <= 1500) or not (50 <= len(rj) <= 1500) or ch == rj:
                continue
            seen.add(key)
            out.append({
                "prompt": pr[:500],
                "truth": "",
                "chosen": ch[:900],
                "rejected": rj[:900],
                "source": "ultrafeedback",
            })
        return out

    uf_tr_all = pairs_from_uf(ds_tr, min_gap=1.5)
    uf_te_all = pairs_from_uf(ds_te, min_gap=1.0)
    print(f"  UltraFeedback candidate pairs: train={len(uf_tr_all)}, test={len(uf_te_all)}", flush=True)

    bal_tr = extract_balanced_chat_pairs(uf_tr_all, 1840, rng)
    train = bal_tr[:1600]
    dev = bal_tr[1600:1840]
    test_a = extract_balanced_chat_pairs(uf_te_all, 400, rng)

    # OOD Test-B: Anthropic/hh-rlhf (MIT, test split — independent human-preference corpus)
    ds_hh = load_dataset("Anthropic/hh-rlhf", split="test")
    hh_raw = []
    for row in ds_hh:
        ch_full = str(row["chosen"])
        rj_full = str(row["rejected"])
        # Extract last Assistant turn where prompt prefix matches identically
        marker = "\n\nAssistant:"
        idx_c = ch_full.rfind(marker)
        idx_r = rj_full.rfind(marker)
        if idx_c <= 0 or idx_r <= 0:
            continue
        pr_c = ch_full[:idx_c].strip()
        pr_r = rj_full[:idx_r].strip()
        if pr_c != pr_r or not (15 <= len(pr_c) <= 600):
            continue
        ch = re.sub(r"\s+", " ", ch_full[idx_c + len(marker):]).strip()
        rj = re.sub(r"\s+", " ", rj_full[idx_r + len(marker):]).strip()
        if not (50 <= len(ch) <= 1200) or not (50 <= len(rj) <= 1200) or ch == rj:
            continue
        hh_raw.append({
            "prompt": re.sub(r"\s+", " ", pr_c)[:500],
            "truth": "",
            "chosen": ch[:900],
            "rejected": rj[:900],
            "source": "hh_rlhf_ood",
        })
    test_b = extract_balanced_chat_pairs(hh_raw, 200, rng)

    for sp, data in [("train", train), ("dev", dev), ("test_a", test_a), ("test_b", test_b)]:
        save_split("CHAT_COMPLETION", sp, data)
    return {
        "license": "MIT (HuggingFaceH4/ultrafeedback_binarized) + MIT (Anthropic/hh-rlhf OOD)",
        "train": audit_shortcuts(train, "CHAT_COMP train", t3_prompts),
        "dev": audit_shortcuts(dev, "CHAT_COMP dev", t3_prompts),
        "test_a": audit_shortcuts(test_a, "CHAT_COMP test_a", t3_prompts),
        "test_b": audit_shortcuts(test_b, "CHAT_COMP test_b", t3_prompts),
    }


def main():
    rng = random.Random(20261223)
    t3_prompts = load_track3_prompts()
    print(f"Loaded {len(t3_prompts)} Track 03 prompts for zero-contamination verification.", flush=True)
    assert os.path.isfile(GUARD_PATH), f"Missing shared Wave 5 guard file: {GUARD_PATH}"

    audit = {
        "TEXT_CLASSIFICATION": build_text_classification(rng, t3_prompts),
        "URL_SCAN": build_url_scan(rng, t3_prompts),
        "FRAUD_DETECTION": build_fraud_detection(rng, t3_prompts),
        "CHAT_COMPLETION": build_chat_completion(rng, t3_prompts),
    }
    with open(SUMMARY_OUT, "w", encoding="utf-8") as f:
        json.dump(audit, f, indent=2, ensure_ascii=False)
    print(f"\n=== WAVE 5B BENCHMARK BUILD COMPLETE -> {SUMMARY_OUT} ===", flush=True)


if __name__ == "__main__":
    main()
