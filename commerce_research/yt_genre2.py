"""YouTube Data API v3 (part 2): (A) add Japanese 'neuroscience/psychology paper-based self-transformation' channels; (B) per-video table for ALL candidate channels (old philosophy set + new); (C) top comments of a few videos. Usage: python3 yt_genre2.py OUT_DIR. Needs YOUTUBE_API_KEY."""
import csv, datetime, glob, json, os, re, sys, time, urllib.parse, urllib.request
KEY = os.environ["YOUTUBE_API_KEY"]; OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
units = 0
def api(path, **p):
    global units
    p["key"] = KEY; units += 100 if path == "search" else 1
    return json.loads(urllib.request.urlopen("https://www.googleapis.com/youtube/v3/" + path + "?" + urllib.parse.urlencode(p), timeout=40).read())
def dur(s):
    m = re.fullmatch(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", s or ""); h, mi, se = [int(x or 0) for x in m.groups()] if m else (0, 0, 0); return h * 3600 + mi * 60 + se
old = json.load(open(sorted(glob.glob("docs/projects/global_demand/data/ytgenre_*/yt_genre.json"))[-1]))
cands = {r["channel"]: ("philo_search", r["hits"]) for r in old["channels"] if "channel" in r}
after = (datetime.datetime.utcnow() - datetime.timedelta(days=150)).strftime("%Y-%m-%dT00:00:00Z")
QS = ["脳科学 潜在意識 変わる 解説", "脳科学 論文 研究 習慣 解説", "心理学 研究 論文 変わりたい 解説", "潜在意識 書き換え 脳科学", "自己肯定感 脳科学 研究 解説", "脳 習慣 変える 心理学 実験", "マインドセット 脳科学 ナレーション 解説", "内田博 脳科学 潜在意識"]
qinfo = {}
for q in QS:
    try:
        d = api("search", part="snippet", q=q, type="video", regionCode="JP", relevanceLanguage="ja", maxResults=50, publishedAfter=after, order="viewCount")
        qinfo[q] = len(d.get("items", []))
        for it in d["items"]:
            c = it["snippet"]["channelId"]
            if c not in cands: cands[c] = ("brain_search", 0)
            cands[c] = (cands[c][0], cands[c][1] + 1)
    except Exception as e:
        qinfo[q] = str(e)[:60]
    time.sleep(0.4)
order = sorted(cands, key=lambda c: (cands[c][0] != "brain_search", -cands[c][1]))
brain = [c for c in cands if cands[c][0] == "brain_search"]
brain = sorted(brain, key=lambda c: -cands[c][1])[:30]
allc = list(dict.fromkeys([r["channel"] for r in old["channels"] if "channel" in r][:40] + brain))
CITE = re.compile(r"論文|et al|doi|DOI|ジャーナル|Journal|参考文献|出典|\(20\d\d\)|（20\d\d）|20\d\d年.{0,12}研究|Nature|Science|PubMed|研究チーム|研究によ")
URLP = re.compile(r"https?://")
CLAIM = re.compile(r"必ず|確実|100%|完全に|劇的|科学的に証明|証明された|治る|治す|うつ|病気|脳が変わる|人生が変わる|一瞬で|奇跡")
chrows = []; vrows = []
for c in allc:
    try:
        ch = api("channels", part="snippet,statistics,contentDetails", id=c)["items"][0]
        up = ch["contentDetails"]["relatedPlaylists"]["uploads"]
        ids = [i["contentDetails"]["videoId"] for i in api("playlistItems", part="contentDetails", playlistId=up, maxResults=50).get("items", [])]
        vs = []
        for k in range(0, len(ids), 50):
            vs += api("videos", part="snippet,statistics,contentDetails", id=",".join(ids[k:k + 50]))["items"]
        for v in vs:
            sn = v["snippet"]; ds = sn.get("description", "")
            vrows.append({"channel": c, "vid": v["id"], "pub": sn["publishedAt"][:10], "views": int(v["statistics"].get("viewCount", 0)), "likes": int(v["statistics"].get("likeCount", 0) or 0), "comments": int(v["statistics"].get("commentCount", 0) or 0), "dur": dur(v["contentDetails"]["duration"]), "title": sn["title"][:80],
                          "cite_marker": int(bool(CITE.search(ds))), "url_in_desc": int(bool(URLP.search(ds))), "desc_head": ds[:260].replace("\n"," | "), "claim_word": int(bool(CLAIM.search(sn["title"]))), "desc_len": len(ds)})
        chrows.append({"channel": c, "title": ch["snippet"]["title"][:40], "created": ch["snippet"]["publishedAt"][:10], "subs": ch["statistics"].get("subscriberCount"), "videos": ch["statistics"].get("videoCount"), "src": cands[c][0], "hits": cands[c][1]})
    except Exception as e:
        chrows.append({"channel": c, "error": str(e)[:60]})
    time.sleep(0.3)
with open(OUT + "/videos.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(vrows[0])); w.writeheader(); w.writerows(vrows)
# comments: seed + top video of 5 channels by max views among brain-search channels and philo set
seedvid = "ODR7pf0UGVE"; tops = [seedvid]
bych = {}
for v in vrows:
    if v["dur"] >= 180: bych.setdefault(v["channel"], []).append(v)
for c, vs in sorted(bych.items(), key=lambda kv: -max(x["views"] for x in kv[1]))[:6]:
    tops.append(max(vs, key=lambda x: x["views"])["vid"])
comments = {}
for vid in dict.fromkeys(tops):
    try:
        d = api("commentThreads", part="snippet", videoId=vid, maxResults=100, order="relevance", textFormat="plainText")
        comments[vid] = [{"likes": i["snippet"]["topLevelComment"]["snippet"]["likeCount"], "text": i["snippet"]["topLevelComment"]["snippet"]["textDisplay"][:160]} for i in d.get("items", [])]
    except Exception as e:
        comments[vid] = str(e)[:60]
    time.sleep(0.3)
json.dump({"queries": qinfo, "channels": chrows, "comments": comments, "quota_units": units}, open(OUT + "/channels_comments.json", "w"), ensure_ascii=False, indent=1)
print(units, len(chrows), len(vrows), qinfo)
