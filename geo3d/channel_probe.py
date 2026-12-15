"""Verify ChatGPT's provisional figures for 3D-geography reference channels via YouTube Data API v3.
Reads only public data. Quota: ~1 unit per list call, 100 per search call (budget capped below).
Usage: python geo3d/channel_probe.py OUTDIR   (env YOUTUBE_API_KEY)"""
import json, os, sys, time, urllib.parse, urllib.request

KEY = os.environ.get("YOUTUBE_API_KEY", "")
BASE = "https://www.googleapis.com/youtube/v3/"
spent = 0
HANDLES = ["geolens-jp", "ジオマニア", "ゆる地理", "PracticalEngineering", "WendoverProductions", "TheB1M",
           "RealLifeLore", "GeoWizard", "AtlasPro", "geography-now"]
SEARCHES = ["3D 地理 解説", "地形 3D 地理雑学", "データで見る地理", "3D terrain map explained", "3D map geography animation"]

def get(ep, units, **p):
    global spent
    p["key"] = KEY
    spent += units
    url = BASE + ep + "?" + urllib.parse.urlencode(p)
    for i in range(3):
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                return json.load(r)
        except Exception as e:
            err = str(e)
            time.sleep(2)
    return {"error": err}

def videos(ids):
    out = []
    for i in range(0, len(ids), 50):
        d = get("videos", 1, part="snippet,statistics,contentDetails", id=",".join(ids[i:i+50]))
        out += d.get("items", [])
    return out

def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    res = {"observed_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "channels": [], "searches": []}
    if not KEY:
        res["error"] = "YOUTUBE_API_KEY missing"
    else:
        for h in HANDLES:
            d = get("channels", 1, part="snippet,statistics,contentDetails", forHandle=h)
            items = d.get("items", [])
            if not items:
                res["channels"].append({"handle": h, "found": False, "raw_error": d.get("error")}); continue
            c = items[0]
            up = c["contentDetails"]["relatedPlaylists"]["uploads"]
            ids, tok = [], None
            for _ in range(4):  # up to 200 latest uploads
                pl = get("playlistItems", 1, part="contentDetails", playlistId=up, maxResults=50, **({"pageToken": tok} if tok else {}))
                ids += [x["contentDetails"]["videoId"] for x in pl.get("items", [])]
                tok = pl.get("nextPageToken")
                if not tok: break
            vs = videos(ids)
            res["channels"].append({"handle": h, "found": True, "id": c["id"], "title": c["snippet"]["title"],
                "published": c["snippet"]["publishedAt"], "country": c["snippet"].get("country"),
                "subs": c["statistics"].get("subscriberCount"), "hidden_subs": c["statistics"].get("hiddenSubscriberCount"),
                "video_count": c["statistics"].get("videoCount"), "total_views": c["statistics"].get("viewCount"),
                "videos": [{"id": v["id"], "title": v["snippet"]["title"], "published": v["snippet"]["publishedAt"],
                            "dur": v["contentDetails"]["duration"], "views": v["statistics"].get("viewCount"),
                            "likes": v["statistics"].get("likeCount"), "comments": v["statistics"].get("commentCount")} for v in vs]})
        for q in SEARCHES:
            d = get("search", 100, part="snippet", q=q, type="video", maxResults=25, order="viewCount")
            ids = [x["id"]["videoId"] for x in d.get("items", [])]
            vs = videos(ids)
            res["searches"].append({"q": q, "results": [{"id": v["id"], "channelId": v["snippet"]["channelId"], "channel": v["snippet"]["channelTitle"],
                "title": v["snippet"]["title"], "published": v["snippet"]["publishedAt"], "dur": v["contentDetails"]["duration"],
                "views": v["statistics"].get("viewCount")} for v in vs]})
    res["quota_units_spent"] = spent
    json.dump(res, open(os.path.join(outdir, "channel_probe.json"), "w"), ensure_ascii=False, indent=1)
    print("done, units", spent, "channels", len(res["channels"]))

if __name__ == "__main__":
    main(sys.argv[1])
