"""Free evidence about BGM use in reference videos: fetch full descriptions (credits) + stats via YouTube Data API, and music-site terms pages. Usage: bgm_probe.py OUTDIR"""
import json, os, re, sys, time, urllib.parse, urllib.request
KEY = os.environ.get("YOUTUBE_API_KEY", "")
SITES = ["https://pixabay.com/service/license-summary/", "https://dova-s.jp/_contents/license/", "https://maou.audio/rule/", "https://support.google.com/youtube/answer/3376882?hl=en",
         "https://incompetech.com/music/royalty-free/faq.html", "https://support.google.com/youtube/answer/2797370?hl=en", "https://musopen.org/about/", "https://freemusicarchive.org/legal/Terms_of_Use"]
KW = r"(BGM|bgm|音楽|楽曲|music|Music|Kevin MacLeod|DOVA|魔王魂|Audio Library|Epidemic|Artlist|フリー音源|効果音|ナレーション|VOICEVOX|音声)"
def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30))
def main(out):
    os.makedirs(out, exist_ok=True); res = {"observed_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "videos": [], "sites": []}
    ids = [l.strip() for l in open(os.path.join(os.path.dirname(__file__), "bgm_ids.txt")) if l.strip()]
    for i in range(0, len(ids), 50):
        d = get("https://www.googleapis.com/youtube/v3/videos?" + urllib.parse.urlencode({"part": "snippet,statistics,contentDetails", "id": ",".join(ids[i:i + 50]), "key": KEY}))
        for v in d.get("items", []):
            desc = v["snippet"]["description"]; hits = [l.strip()[:200] for l in desc.splitlines() if re.search(KW, l)]
            res["videos"].append({"id": v["id"], "channel": v["snippet"]["channelTitle"], "title": v["snippet"]["title"][:80], "views": v["statistics"].get("viewCount"), "dur": v["contentDetails"]["duration"], "desc_len": len(desc), "music_lines": hits[:8], "has_synthetic_flag": None})
    for u in SITES:
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (compatible; research-bot)"}), timeout=30) as r:
                h = r.read().decode("utf-8", "replace")
            txt = re.sub(r"\s+", " ", re.sub(r"<(script|style)[^>]*>.*?</\1>|<[^>]+>", " ", h, flags=re.S))
            facts = [m.group(0) for m in re.finditer(r"[^。.]{0,160}(商用|収益|Content ?ID|クレジット|表記|commercial|monetiz|attribution|credit|YouTube|royalt|CC ?BY|public domain|CC0|再配布|登録)[^。.]{0,160}[。.]?", txt, re.I)][:20]
            res["sites"].append({"url": u, "bytes": len(h), "title": (re.search(r"<title>(.*?)</title>", h, re.S).group(1).strip() if re.search(r"<title>(.*?)</title>", h, re.S) else None), "facts": facts})
        except Exception as e:
            res["sites"].append({"url": u, "error": str(e)})
    json.dump(res, open(os.path.join(out, "bgm_probe.json"), "w"), ensure_ascii=False, indent=1)
if __name__ == "__main__": main(sys.argv[1])
