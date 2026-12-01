"""AI companion / chat-friend apps: iTunes Search (official public API) across countries -> rating counts, price, genre, description head; then public review excerpts of the top apps.
No author data stored. 1s spacing. Usage: python3 companion_probe.py OUT"""
import json, sys, time, urllib.request, urllib.parse, os, csv, re
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
UA = "Mozilla/5.0 (compatible; demand-research; low-rate)"
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=25) as r: return r.status, r.read()
    except Exception as e: return getattr(e, "code", 0), str(e).encode()[:200]
terms = {"us": ["ai companion", "ai girlfriend", "ai friend chat", "character ai chat", "replika"], "gb": ["ai companion", "ai friend chat"], "jp": ["AIチャット キャラ", "AI 友達 会話", "AI 恋人", "AIコンパニオン"],
         "kr": ["AI 친구", "AI 챗봇 캐릭터", "AI 연애"], "tw": ["AI 聊天 陪伴", "AI 戀愛 聊天"], "th": ["AI chat romance", "AI เพื่อน"], "br": ["ai companheiro", "ai amigo chat"], "de": ["ki freund chat"], "in": ["ai girlfriend chat"], "id": ["ai teman chat"]}
apps = {}
for cc, ts in terms.items():
    for t in ts:
        s, b = get(f"https://itunes.apple.com/search?term={urllib.parse.quote(t)}&country={cc}&entity=software&limit=25")
        if s == 200:
            for r in json.loads(b).get("results", []):
                a = apps.setdefault(str(r["trackId"]), {"id": r["trackId"], "name": r.get("trackName"), "seller": r.get("sellerName"), "genre": r.get("primaryGenreName"), "price": r.get("price"),
                      "seen": {}, "desc": (r.get("description") or "")[:400].replace("\n", " "), "age_rating": r.get("contentAdvisoryRating"), "released": (r.get("releaseDate") or "")[:10]})
                a["seen"][cc] = {"rating_count": r.get("userRatingCount"), "rating_avg": r.get("averageUserRatingForCurrentVersion") or r.get("averageUserRating"), "price": r.get("price"), "currency": r.get("currency")}
        else: print("search", cc, t, s)
        time.sleep(1)
rx = re.compile(r"companion|girlfriend|boyfriend|friend|character|romance|恋人|キャラ|友達|친구|연애|陪伴|戀愛|聊天|amigo|companheiro|freund|teman|เพื่อน|chat", re.I)
keep = [a for a in apps.values() if rx.search(a["name"] or "") or rx.search(a["desc"])]
for a in keep: a["max_rating_count"] = max((v["rating_count"] or 0) for v in a["seen"].values())
keep.sort(key=lambda a: -a["max_rating_count"])
json.dump(keep, open(f"{OUT}/companion_apps.json", "w"), ensure_ascii=False, indent=1)
print(len(apps), "apps;", len(keep), "kept")
for a in keep[:25]: print(a["max_rating_count"], a["name"][:40], "|", a["seller"], "|", a["genre"], a["price"], list(a["seen"])[:4])
# reviews of top 10
for a in keep[:10]:
    cc = max(a["seen"], key=lambda c: a["seen"][c]["rating_count"] or 0)
    revs = []
    for p in range(1, 4):
        s, b = get(f"https://itunes.apple.com/{cc}/rss/customerreviews/page={p}/id={a['id']}/sortby=mostrecent/json")
        if s != 200: break
        try: ent = [e for e in json.loads(b)["feed"].get("entry", []) if "im:rating" in e]
        except Exception: break
        if not ent: break
        for e in ent: revs.append({"rating": int(e["im:rating"]["label"]), "title": e.get("title", {}).get("label", "")[:100], "text": e.get("content", {}).get("label", "")[:400], "date": e.get("updated", {}).get("label", "")[:10]})
        time.sleep(1)
    json.dump({"app": a["name"], "country": cc, "reviews": revs}, open(f"{OUT}/reviews_{a['id']}_{cc}.json", "w"), ensure_ascii=False)
    print("reviews", a["name"][:30], cc, len(revs))
