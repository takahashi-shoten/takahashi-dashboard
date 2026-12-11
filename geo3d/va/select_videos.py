"""Select Japanese history explainers (15-25 min) from the research DB: hits (high views) + counter-examples (same channels, low views). Usage: select_videos.py DB OUT.json"""
import json, re, sqlite3, sys
db, out = sys.argv[1], sys.argv[2]
con = sqlite3.connect(db); con.row_factory = sqlite3.Row
HIST = re.compile(r"(歴史|戦国|信長|秀吉|家康|本能寺|関ヶ原|幕末|維新|明治|江戸|鎌倉|平安|室町|日本史|武将|将軍|大名|天皇|源平|武田|上杉|真田|新選組|坂本龍馬)")
KANA = re.compile(r"[぀-ヿ]")
rows = con.execute("""SELECT v.video_id, v.title, v.channel_id, v.published_at, v.duration_s, s.view_count,
 (SELECT subscriber_count FROM channel_snapshots c WHERE c.channel_id=v.channel_id AND subscribers_hidden=0 ORDER BY observed_at DESC LIMIT 1) AS subs,
 (SELECT title FROM channels ch WHERE ch.channel_id=v.channel_id) AS channel
 FROM videos v JOIN video_snapshots s ON s.video_id=v.video_id
 WHERE s.observed_at=(SELECT MAX(observed_at) FROM video_snapshots WHERE video_id=v.video_id)
 AND v.duration_s BETWEEN 900 AND 1500 AND v.unavailable_at IS NULL""").fetchall()
cand = [dict(r) for r in rows if HIST.search(r["title"] or "") and KANA.search(r["title"] or "") and r["view_count"] is not None]
hits, seen = [], set()
for r in sorted(cand, key=lambda r: -r["view_count"]):
    if r["channel_id"] in seen: continue
    seen.add(r["channel_id"]); hits.append(r)
    if len(hits) == 5: break
for r in hits: r["role"] = "hit"; r["views_per_sub"] = round(r["view_count"] / r["subs"], 2) if r.get("subs") else None
counters = []
for h in hits:
    same = sorted([r for r in cand if r["channel_id"] == h["channel_id"] and r["video_id"] != h["video_id"]], key=lambda r: r["view_count"])
    if same and same[0]["view_count"] < 0.1 * h["view_count"]: counters.append(dict(same[0], role="counter(same channel, low views)", views_per_sub=round(same[0]["view_count"] / h["subs"], 3) if h.get("subs") else None))
    if len(counters) == 2: break
json.dump({"candidates_considered": len(cand), "hits": hits, "counters": counters}, open(out, "w"), ensure_ascii=False, indent=1)
for r in hits + counters: print(r["role"], r["video_id"], r["channel"], r["view_count"], r.get("subs"), r["published_at"][:10], r["duration_s"], r["title"][:30])
