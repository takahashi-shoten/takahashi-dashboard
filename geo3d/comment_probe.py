"""Fetch top-relevance public comments of a few reference videos (YouTube Data API v3, 1 unit/call). Usage: comment_probe.py OUTDIR"""
import json, os, sys, time, urllib.parse, urllib.request
KEY = os.environ.get("YOUTUBE_API_KEY", "")
IDS = ["vYb7WBUuvec", "n1XuwlQwczY", "rVgZlUqAXZk", "RL8l3MidHxw", "IPt9sq2MbYk", "6KQebv6DhKk"]
def get(**p):
    p["key"] = KEY
    try:
        with urllib.request.urlopen("https://www.googleapis.com/youtube/v3/commentThreads?" + urllib.parse.urlencode(p), timeout=30) as r:
            return json.load(r)
    except Exception as e:
        return {"error": str(e)}
def main(out):
    os.makedirs(out, exist_ok=True); res = {"observed_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "videos": {}}
    for v in IDS:
        d = get(part="snippet", videoId=v, order="relevance", maxResults=100, textFormat="plainText")
        res["videos"][v] = d.get("error") or [{"text": i["snippet"]["topLevelComment"]["snippet"]["textDisplay"],
            "likes": i["snippet"]["topLevelComment"]["snippet"]["likeCount"]} for i in d.get("items", [])]
    json.dump(res, open(os.path.join(out, "comment_probe.json"), "w"), ensure_ascii=False, indent=1)
if __name__ == "__main__": main(sys.argv[1])
