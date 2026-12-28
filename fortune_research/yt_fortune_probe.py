"""占い系日本語動画の実測(YouTube Data API v3、公式。クォータのみ・費用0円)。『実績なしでも売れる経路』の比較材料: チャンネル登録者数別の再生数、検証/統計系、AI表示、年末年始の需要。
検索結果は上位抽出のサンプル(市場全体の確率ではない)。登録者数は取得時点の値。Usage: python3 yt_fortune_probe.py OUT.json"""
import json, os, sys, time, datetime, statistics, requests
KEY = os.environ["YOUTUBE_API_KEY"]; B = "https://www.googleapis.com/youtube/v3/"
def get(ep, **p):
    p["key"] = KEY
    for i in range(3):
        r = requests.get(B + ep, params=p, timeout=40)
        if r.status_code == 200: return r.json()
        time.sleep(3 * (i + 1))
    raise RuntimeError(f"{ep}: {r.status_code} {r.text[:150]}")
GROUPS = {
 "A_一般の占い(星座・タロット・四柱推命・数秘)": ["12星座 運勢", "タロット 恋愛 占い", "四柱推命", "数秘術 占い", "星座占い 今週"],
 "B_統計・検証系(研究所型)": ["星座 統計 検証", "血液型 性格 統計", "占い 科学 検証", "四柱推命 統計 検証", "占星術 検証 データ"],
 "C_AI表示の占い": ["AI占い", "AI 占い 星座", "ChatGPT 占い", "AI タロット"],
 "D_年末年始の大需要(2027年運勢)": ["2027年 運勢", "2027年 12星座 運勢", "2027年 占い 年運"],
}
SINCE = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=120)).strftime("%Y-%m-%dT00:00:00Z")
now = datetime.datetime.now(datetime.timezone.utc)
def age_days(s): return (now - datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))).days
out = {"observed_at": now.isoformat(timespec="seconds"), "since": SINCE, "groups": {}, "quota_units_est": 0}
for g, qs in GROUPS.items():
    vids = {}
    for q in qs:
        ids = [it["id"]["videoId"] for it in get("search", part="id", type="video", q=q, publishedAfter=SINCE, order="viewCount", maxResults=50, relevanceLanguage="ja", regionCode="JP", safeSearch="none").get("items", []) if it.get("id", {}).get("videoId")]
        out["quota_units_est"] += 100
        for i in ids: vids.setdefault(i, q)
        time.sleep(0.5)
    ids = list(vids); vs = []
    for i in range(0, len(ids), 50):
        vs += get("videos", part="snippet,statistics", id=",".join(ids[i:i+50]), maxResults=50).get("items", []); out["quota_units_est"] += 1
    chans = sorted({v["snippet"]["channelId"] for v in vs}); cs = {}
    for i in range(0, len(chans), 50):
        for c in get("channels", part="snippet,statistics", id=",".join(chans[i:i+50]), maxResults=50).get("items", []): cs[c["id"]] = c
        out["quota_units_est"] += 1
    rows = []
    for v in vs:
        c = cs.get(v["snippet"]["channelId"]); 
        if not c: continue
        subs = int(c["statistics"].get("subscriberCount", 0)) if not c["statistics"].get("hiddenSubscriberCount") else None
        rows.append({"views": int(v["statistics"].get("viewCount", 0)), "subs": subs, "vid_age": age_days(v["snippet"]["publishedAt"]), "ch_age": age_days(c["snippet"]["publishedAt"]), "title": v["snippet"]["title"][:60], "ch": c["snippet"]["title"][:30], "query": vids[v["id"]]})
    def bucket(s): return "非公開" if s is None else "<1,000" if s < 1000 else "1,000-9,999" if s < 10000 else "10,000-99,999" if s < 100000 else "100,000+"
    agg = {}
    for r in rows:
        a = agg.setdefault(bucket(r["subs"]), []); a.append(r["views"])
    summ = {b: {"動画数": len(v), "再生数中央値": int(statistics.median(v)), "1万再生以上": sum(1 for x in v if x >= 10000), "10万再生以上": sum(1 for x in v if x >= 100000)} for b, v in agg.items()}
    small = sorted([r for r in rows if r["subs"] is not None and r["subs"] < 1000 and r["views"] >= 10000], key=lambda r: -r["views"])[:5]
    out["groups"][g] = {"queries": qs, "videos": len(rows), "by_subscriber_bucket": summ, "small_channel_hits(<1000subs,>=1万再生)": small,
                        "titles_with_AI": sum(1 for r in rows if "AI" in r["title"].upper() or "ＡＩ" in r["title"]), "median_views_all": int(statistics.median([r["views"] for r in rows])) if rows else 0}
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1); print(json.dumps({g: {"n": v["videos"], "small": v["by_subscriber_bucket"].get("<1,000")} for g, v in out["groups"].items()}, ensure_ascii=False), out["quota_units_est"])
