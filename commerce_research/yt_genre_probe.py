"""YouTube Data API v3: Japanese philosophy/psychology/life-advice minimal-animation channels. Seed video -> channel; keyword searches (recent 120 days) -> candidate channels; per-channel stats + last <=50 uploads (views, duration, publish date, synthetic-media flag). Usage: python3 yt_genre_probe.py OUT_DIR. Needs YOUTUBE_API_KEY (Actions secret)."""
import csv, datetime, json, os, re, statistics, sys, time, urllib.parse, urllib.request
KEY = os.environ["YOUTUBE_API_KEY"]; OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
units = 0
def api(path, **p):
    global units
    p["key"] = KEY
    cost = 100 if path == "search" else 1
    r = urllib.request.urlopen("https://www.googleapis.com/youtube/v3/" + path + "?" + urllib.parse.urlencode(p), timeout=40)
    units += cost
    return json.loads(r.read())
def dur(s):
    m = re.fullmatch(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", s or ""); h, mi, se = [int(x or 0) for x in m.groups()] if m else (0, 0, 0)
    return h * 3600 + mi * 60 + se
seed = api("videos", part="snippet,statistics,contentDetails,status", id="ODR7pf0UGVE")["items"]
out = {"seed": None, "queries": {}, "channels": []}
cands = {}
if seed:
    s = seed[0]; out["seed"] = {"channel": s["snippet"]["channelId"], "title": s["snippet"]["title"], "published": s["snippet"]["publishedAt"], "views": s["statistics"].get("viewCount"), "likes": s["statistics"].get("likeCount"), "comments": s["statistics"].get("commentCount"), "duration_s": dur(s["contentDetails"]["duration"]), "synthetic_flag": s.get("status", {}).get("containsSyntheticMedia"), "tags": s["snippet"].get("tags", [])[:15], "desc_head": s["snippet"]["description"][:300]}
    cands[s["snippet"]["channelId"]] = 99
after = (datetime.datetime.utcnow() - datetime.timedelta(days=120)).strftime("%Y-%m-%dT00:00:00Z")
QS = ["哲学 心理 解説 アニメ", "生き方 哲学 ミニマル アニメーション", "人間関係 心理学 解説 アニメ", "比べて苦しい 心の持ち方", "ストア哲学 生き方", "ニーチェ 名言 解説 アニメ", "孤独 哲学 解説", "仏教 生き方 アニメ 解説", "満たされない 心理 哲学", "渋男 哲学 心理"]
for q in QS:
    try:
        d = api("search", part="snippet", q=q, type="video", regionCode="JP", relevanceLanguage="ja", maxResults=50, publishedAfter=after, order="viewCount")
    except Exception as e:
        out["queries"][q] = str(e)[:80]; continue
    out["queries"][q] = len(d.get("items", []))
    for it in d.get("items", []):
        c = it["snippet"]["channelId"]; cands[c] = cands.get(c, 0) + 1
    time.sleep(0.5)
ranked = sorted(cands, key=lambda c: -cands[c])[:40]
rows = []
for c in ranked:
    try:
        ch = api("channels", part="snippet,statistics,contentDetails", id=c)["items"][0]
        up = ch["contentDetails"]["relatedPlaylists"]["uploads"]
        ids = []; tok = None
        for _ in range(1):
            pl = api("playlistItems", part="contentDetails", playlistId=up, maxResults=50, **({"pageToken": tok} if tok else {}))
            ids += [i["contentDetails"]["videoId"] for i in pl.get("items", [])]; tok = pl.get("nextPageToken")
        vs = []
        for k in range(0, len(ids), 50):
            vs += api("videos", part="snippet,statistics,contentDetails,status", id=",".join(ids[k:k + 50]))["items"]
        now = datetime.datetime.utcnow()
        vids = []
        for v in vs:
            vids.append({"id": v["id"], "pub": v["snippet"]["publishedAt"][:10], "views": int(v["statistics"].get("viewCount", 0)), "dur": dur(v["contentDetails"]["duration"]), "synthetic": v.get("status", {}).get("containsSyntheticMedia")})
        long_ = [x for x in vids if x["dur"] >= 180]
        views = [x["views"] for x in long_] or [0]
        pub = ch["snippet"]["publishedAt"][:10]
        last90 = [x for x in vids if (now - datetime.datetime.fromisoformat(x["pub"])).days <= 90]
        rows.append({"channel": c, "title": ch["snippet"]["title"][:40], "created": pub, "subs": ch["statistics"].get("subscriberCount") if not ch["statistics"].get("hiddenSubscriberCount") else "hidden", "video_count": ch["statistics"].get("videoCount"), "total_views": ch["statistics"].get("viewCount"), "hits": cands[c],
                     "n_long_sampled": len(long_), "median_views": int(statistics.median(views)), "max_views": max(views), "p25_views": int(statistics.quantiles(views, n=4)[0]) if len(views) >= 4 else min(views), "share_under_1k": round(sum(v < 1000 for v in views) / len(views), 2),
                     "uploads_last90d": len(last90), "first_sampled_pub": min(x["pub"] for x in vids) if vids else "", "synthetic_flag_count": sum(1 for x in vids if x["synthetic"]), "top3": sorted(long_, key=lambda x: -x["views"])[:3]})
    except Exception as e:
        rows.append({"channel": c, "error": str(e)[:80]})
    time.sleep(0.3)
out["channels"] = rows; out["quota_units"] = units
json.dump(out, open(OUT + "/yt_genre.json", "w"), ensure_ascii=False, indent=1)
print(units, len(rows), out["queries"])
