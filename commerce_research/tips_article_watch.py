"""Daily public observation of OUR Tips article (price, review count/score, ranking text, review-status text, update date). Public page only. Usage: python3 tips_article_watch.py"""
import csv, datetime, html, os, re, sys, urllib.request
URL = "https://tips.jp/u/ai-shikaku/a/GdSf4Ppy"
OUT = "docs/projects/global_demand/data/tips_article_series.csv"
UA = {"User-Agent": "Mozilla/5.0 (research; low-rate)", "Accept-Language": "ja"}
row = {"observed_utc": datetime.datetime.utcnow().isoformat(timespec="seconds") + "Z", "status": "", "price": "", "review_score": "", "review_count": "", "ranking": "", "pending_review_text": "", "updated": "", "points": "", "len": "", "card_number": "", "followers": ""}
try:
    r = urllib.request.urlopen(urllib.request.Request(URL, headers=UA), timeout=30); b = r.read().decode("utf-8", "ignore"); row["status"] = r.status
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
    row["len"] = len(t)
    m = re.search(r"¥\s*([\d,]+)", t); row["price"] = m.group(1) if m else ""
    m = re.search(r"平均レビュースコア\s*([\d.]+)\s*\(\s*(\d+)件", t)
    if m: row["review_score"], row["review_count"] = m.group(1), m.group(2)
    else: row["review_count"] = "0" if "レビュー" in t else ""
    m = re.search(r"人気ランキング\s*(\d+)位", t); row["ranking"] = m.group(1) if m else ""
    row["pending_review_text"] = "審査中" if re.search(r"審査中|審査が終わる", t) else ""
    m = re.search(r"最終更新日：\s*([\d/]+)", t); row["updated"] = m.group(1) if m else ""
    m = re.search(r"([\d,]+)\s*ポイント獲得", t); row["points"] = m.group(1) if m else ""
    try:
        pb = urllib.request.urlopen(urllib.request.Request("https://tips.jp/u/ai-shikaku", headers=UA), timeout=30).read().decode("utf-8", "ignore")
        pt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", pb, flags=re.S))))
        m = re.search(r"#応用情報技術者\s+([\d,]+)\s*¥", pt); row["card_number"] = m.group(1) if m else ""
        m = re.search(r"([\d,]+)\s*フォロワー", pt); row["followers"] = m.group(1) if m else ""
    except Exception as e:
        row["card_number"] = "ERR"
except Exception as e:
    row["status"] = "ERR " + str(e)[:60]
new = not os.path.exists(OUT)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "a", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(row)); 
    if new: w.writeheader()
    w.writerow(row)
print(row)
