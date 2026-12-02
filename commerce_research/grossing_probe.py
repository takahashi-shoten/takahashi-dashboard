"""Top-grossing / top-free app rankings (Apple public RSS, many countries) + iTunes Lookup details. Rank by revenue is a PUBLIC DISPLAY (not revenue amounts).
Stdlib only, 1s spacing. Usage: python3 grossing_probe.py OUT"""
import json, sys, time, urllib.request, os, csv, datetime
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
UA = "Mozilla/5.0 (compatible; demand-research; low-rate)"
NOW = datetime.datetime.utcnow().isoformat() + "Z"
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=25) as r: return r.status, r.read()
    except Exception as e: return getattr(e, "code", 0), str(e).encode()[:200]
cc_list = ["jp","us","gb","de","fr","kr","tw","cn","br","in","id","th","vn","mx","au","ca","es","it","tr","sa","ru","ph"]
status = {}; ranks = {}
for cc in cc_list:
    s, b = get(f"https://itunes.apple.com/{cc}/rss/topgrossingapplications/limit=100/json")
    status[f"legacy_grossing_{cc}"] = s
    got = False
    if s == 200:
        try:
            for i, e in enumerate(json.loads(b)["feed"]["entry"], 1):
                ranks.setdefault((cc, "grossing"), []).append((i, e["id"]["attributes"]["im:id"], e["im:name"]["label"], e["category"]["attributes"]["label"], e["im:price"]["attributes"]["amount"]))
            got = True
        except Exception as ex: status[f"parse_{cc}"] = str(ex)[:80]
    time.sleep(1)
    s2, b2 = get(f"https://rss.applemarketingtools.com/api/v2/{cc}/apps/top-free/100/apps.json")
    status[f"mt_free_{cc}"] = s2
    if s2 == 200:
        try:
            for i, a in enumerate(json.loads(b2)["feed"]["results"], 1):
                ranks.setdefault((cc, "free"), []).append((i, a["id"], a["name"], (a.get("genres") or [{}])[0].get("name", ""), ""))
        except Exception: pass
    time.sleep(1)
json.dump({"observed_at": NOW, "status": status}, open(f"{OUT}/status.json", "w"), indent=1)
ids = {}
for (cc, kind), lst in ranks.items():
    for r in lst: ids.setdefault(cc, set()).add(str(r[1]))
det = {}
for cc, s in ids.items():
    s = list(s)
    for j in range(0, len(s), 100):
        st, b = get(f"https://itunes.apple.com/lookup?id={','.join(s[j:j+100])}&country={cc}")
        if st == 200:
            for r in json.loads(b).get("results", []):
                det[(cc, str(r["trackId"]))] = r
        time.sleep(1)
rows = []
for (cc, kind), lst in ranks.items():
    for rank, aid, name, cat, price in lst:
        d = det.get((cc, str(aid)), {})
        rows.append({"country": cc, "list": kind, "rank": rank, "id": aid, "name": name, "genre": d.get("primaryGenreName") or cat, "price": d.get("price", price),
                     "currency": d.get("currency"), "rating_avg": d.get("averageUserRating"), "rating_count": d.get("userRatingCount"),
                     "seller": d.get("sellerName"), "released": (d.get("releaseDate") or "")[:10], "observed_at": NOW})
with open(f"{OUT}/apple_rankings.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]) if rows else ["none"]); w.writeheader(); w.writerows(rows)
print(len(rows), "rows;", {k: v for k, v in status.items() if v != 200})
