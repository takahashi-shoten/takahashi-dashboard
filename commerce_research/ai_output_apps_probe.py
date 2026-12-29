"""iTunes Search API (public) for AI-output / paste-and-get-result apps, JP and US. Records price, rating count, seller, release date; then product-page IAP list for the top few. Public display only, 1.5s spacing. Usage: python3 ai_output_apps_probe.py OUT.json"""
import json, re, sys, time, urllib.request, urllib.parse, html
Q = {"jp": ["AI 履歴書", "AI 志望動機", "AI エントリーシート", "AI 面接 練習", "AI 手紙 文章作成", "AI 占い", "AI 夢占い", "AI 診断 写真", "AI 議事録 文字起こし", "AI 英文 添削", "AI 作文", "AI 小論文", "AI 家計簿 レシート", "AI 献立", "AI 名前 命名", "AI 写真 証明写真", "AI 年賀状", "AI resume"],
     "us": ["ai resume builder", "ai cover letter", "ai interview practice", "ai essay writer", "ai headshot", "ai tarot reading", "ai dream interpreter", "ai palm reading", "ai transcription meeting", "ai text message reply", "ai wedding speech", "ai love letter", "ai baby name", "ai tattoo design", "ai photo restore", "ai homework solver"]}
def get(u):
    return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (research; low-rate)"}), timeout=30).read())
seen = {}; out = {"queries": {}, "apps": []}
for cc, qs in Q.items():
    for q in qs:
        try:
            d = get("https://itunes.apple.com/search?" + urllib.parse.urlencode({"term": q, "country": cc, "entity": "software", "limit": 25}))
        except Exception as e:
            out["queries"][cc + ":" + q] = str(e)[:80]; time.sleep(1.5); continue
        out["queries"][cc + ":" + q] = len(d.get("results", []))
        for r in d.get("results", []):
            k = (cc, r["trackId"])
            if k in seen: seen[k]["queries"].append(q); continue
            seen[k] = {"cc": cc, "id": r["trackId"], "name": r["trackName"][:60], "seller": r.get("sellerName", "")[:40], "price": r.get("price"), "genre": r.get("primaryGenreName"), "rating_count": r.get("userRatingCount"), "rating": r.get("averageUserRating"), "released": (r.get("releaseDate") or "")[:10], "updated": (r.get("currentVersionReleaseDate") or "")[:10], "desc": re.sub(r"\s+", " ", r.get("description", ""))[:160], "queries": [q]}
        time.sleep(1.5)
apps = sorted(seen.values(), key=lambda a: -(a["rating_count"] or 0))
out["apps"] = apps
# IAP lists for top 14 by ratings among non-giants (rating_count<2M)
cands = [a for a in apps if (a["rating_count"] or 0) < 2_000_000][:14]
for a in cands:
    try:
        b = urllib.request.urlopen(urllib.request.Request(f"https://apps.apple.com/{a['cc']}/app/id{a['id']}", headers={"User-Agent": "Mozilla/5.0 (research; low-rate)", "Accept-Language": "ja,en"}), timeout=25).read().decode("utf-8", "ignore")
        t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
        m = re.search(r"(App内課金|In-App Purchases)(.{0,600})", t)
        a["iap_block"] = m.group(0)[:450] if m else None
    except Exception as e:
        a["iap_block"] = "ERR " + str(e)[:60]
    time.sleep(2)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print(len(apps))
