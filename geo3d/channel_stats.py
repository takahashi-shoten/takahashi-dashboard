"""Public channel stats via YouTube Data API (public data only). Usage: channel_stats.py CHANNEL_ID OUT.json"""
import json, os, statistics, sys, urllib.parse, urllib.request
from datetime import datetime
key = os.environ["YOUTUBE_API_KEY"]
def get(path, **q):
    q["key"] = key; return json.loads(urllib.request.urlopen("https://www.googleapis.com/youtube/v3/" + path + "?" + urllib.parse.urlencode(q), timeout=40).read())
cid, out = sys.argv[1], sys.argv[2]
ch = get("channels", part="snippet,statistics,contentDetails,brandingSettings", id=cid)["items"][0]; up = ch["contentDetails"]["relatedPlaylists"]["uploads"]
ids = []; tok = None
while len(ids) < 200:
    r = get("playlistItems", part="contentDetails", playlistId=up, maxResults=50, **({"pageToken": tok} if tok else {})); ids += [i["contentDetails"]["videoId"] for i in r["items"]]; tok = r.get("nextPageToken")
    if not tok: break
vids = []
for i in range(0, len(ids), 50):
    for v in get("videos", part="snippet,statistics,contentDetails", id=",".join(ids[i:i + 50]))["items"]:
        vids.append({"id": v["id"], "title": v["snippet"]["title"], "published": v["snippet"]["publishedAt"], "duration": v["contentDetails"]["duration"], "views": int(v["statistics"].get("viewCount", 0)), "likes": int(v["statistics"].get("likeCount", 0)), "comments": int(v["statistics"].get("commentCount", 0))})
vids.sort(key=lambda x: x["published"]); d = [datetime.fromisoformat(v["published"].replace("Z", "+00:00")) for v in vids]
gaps = [(b - a).total_seconds() / 86400 for a, b in zip(d, d[1:])]; vs = [v["views"] for v in vids]
res = {"channel": {"title": ch["snippet"]["title"], "created": ch["snippet"]["publishedAt"], "country": ch["snippet"].get("country"), "subscribers": ch["statistics"].get("subscriberCount"), "hidden_subs": ch["statistics"].get("hiddenSubscriberCount"), "total_views": ch["statistics"].get("viewCount"), "video_count": ch["statistics"].get("videoCount"), "description": ch["snippet"].get("description", "")[:500]},
       "fetched_uploads": len(vids), "first_upload": vids[0]["published"] if vids else None, "last_upload": vids[-1]["published"] if vids else None, "median_gap_days": round(statistics.median(gaps), 1) if gaps else None, "views_median": statistics.median(vs) if vs else None, "views_max": max(vs) if vs else None, "views_min": min(vs) if vs else None, "videos": vids}
json.dump(res, open(out, "w"), ensure_ascii=False, indent=1); print(json.dumps({k: v for k, v in res.items() if k != "videos"}, ensure_ascii=False)[:1500])
