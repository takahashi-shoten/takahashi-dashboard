"""Fetch PUBLIC customer reviews (Apple RSS customer-review feed) of selected PAID apps, to test emotion hypotheses with buyers' own words.
No author names/ids stored (text, title, rating, date, version only). Low rate (1s). Stdlib only. Usage: python3 emotion_reviews.py OUT
Emotion-word counts use small multilingual lexicons (transparent, crude): they show prevalence of words, not proof of motive."""
import json, sys, time, urllib.request, os, re, collections
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
UA = "Mozilla/5.0 (compatible; demand-research; low-rate)"
# (emotion_group, app_id, country, label)
APPS = [("sleep/anxiety", 1164801111, "us", "AutoSleep"), ("sleep/anxiety", 289894882, "us", "White Noise"),
        ("parent worry", 432791399, "us", "Cloud Baby Monitor"), ("health fear", 586149216, "us", "Monash FODMAP"),
        ("health fear", 647038074, "au", "Anxiety Release EMDR"),
        ("exam anxiety", None, "gb", "Driving Theory Test 4 in 1 Kit"), ("exam anxiety", None, "gb", "Life in the UK 2026 Test Prep"),
        ("exam anxiety", None, "de", "Führerschein 2026 GOLD"),
        ("money worry", None, "tw", "理財幫手 AndroMoney"), ("money worry", None, "tw", "秒速記帳 1SecMoney"), ("money worry", None, "mx", "Money Pro: Personal Finance AR"),
        ("child learning hope", None, "gb", "Teach Your Monster to Read"), ("child learning hope", None, "gb", "Spelling Shed")]
def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=25) as r: return r.status, r.read()
    except Exception as e: return 0, str(e).encode()[:200]
import csv, glob
ap = {}
for f in glob.glob("docs/projects/global_demand/data/probe_*/apple_top_paid.csv"):
    for r in csv.DictReader(open(f)): ap[(r["country"], r["name"])] = r["id"]
B = {"en": ["anxi", "worr", "stress", "panic", "fear", "scared", "nervous", "afraid", "can't sleep", "insomnia", "exhaust", "overwhelm", "fail", "stuck", "frustrat", "embarrass", "guilt", "lonely", "depress"],
     "de": ["angst", "sorge", "stress", "nervös", "durchfall", "prüfung", "versag"], "zh": ["焦慮", "擔心", "壓力", "煩", "不安", "怕", "亂花", "沒錢", "存不到"], "es": ["ansied", "preocup", "estrés", "miedo", "deud"]}
A = {"en": ["relief", "peace", "calm", "confiden", "finally", "love", "happy", "trust", "reassur", "helped", "saved", "passed", "worth", "sleep better", "slept", "control", "organized", "grateful", "recommend"],
     "de": ["bestanden", "sicher", "beruhig", "zufrieden", "hilfreich", "empfehle", "gelassen"], "zh": ["安心", "放心", "有條理", "掌握", "習慣", "方便", "推薦", "推荐", "省錢", "開心", "喜歡"], "es": ["tranquil", "control", "organiz", "recomiendo", "útil", "ayuda"]}
lang = {"us": "en", "gb": "en", "au": "en", "de": "de", "tw": "zh", "mx": "es"}
summary = []
for grp, aid, cc, label in APPS:
    aid = aid or ap.get((cc, label)) or next((v for (c, n), v in ap.items() if c == cc and n.startswith(label[:14])), None)
    if not aid: print("no id", label); continue
    revs = []
    for p in range(1, 6):
        s, b = get(f"https://itunes.apple.com/{cc}/rss/customerreviews/page={p}/id={aid}/sortby=mostrecent/json")
        if s != 200: print(label, p, s); break
        try: ent = json.loads(b)["feed"].get("entry", [])
        except Exception: break
        ent = [e for e in ent if "im:rating" in e]
        if not ent: break
        for e in ent:
            revs.append({"rating": int(e["im:rating"]["label"]), "title": e.get("title", {}).get("label", "")[:120], "text": e.get("content", {}).get("label", "")[:500],
                         "date": e.get("updated", {}).get("label", "")[:10]})
        time.sleep(1)
    json.dump(revs, open(f"{OUT}/reviews_{cc}_{aid}.json", "w"), ensure_ascii=False)
    L = lang[cc]; n = len(revs)
    def hit(words, t): t = t.lower(); return any(w in t for w in words)
    bh = sum(hit(B[L], r["title"] + " " + r["text"]) for r in revs); ah = sum(hit(A[L], r["title"] + " " + r["text"]) for r in revs)
    summary.append({"group": grp, "app": label, "country": cc, "id": aid, "n_reviews": n, "avg_rating": round(sum(r["rating"] for r in revs) / n, 2) if n else None,
                    "share_B_escape_words": round(bh / n, 3) if n else None, "share_A_gain_words": round(ah / n, 3) if n else None, "dates": [min((r["date"] for r in revs), default=""), max((r["date"] for r in revs), default="")]})
    print(summary[-1])
json.dump(summary, open(f"{OUT}/summary.json", "w"), ensure_ascii=False, indent=1)
