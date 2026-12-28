"""Tips public market sample: category 'その他テクノロジー'/'ビジネス'/'マネー' new + ranking pages -> article pages (published date, price, review count/score, ranking text) and writer profile pages (followers, articles, X link). Public pages only, 1.5s spacing, <=70 article + <=50 profile fetches. Usage: python3 tips_market_probe.py OUT.json"""
import json, re, sys, time, urllib.request, urllib.parse, html
UA = {"User-Agent": "Mozilla/5.0 (research; low-rate)", "Accept-Language": "ja"}
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read().decode("utf-8", "ignore")
def txt(b): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
base = "https://tips.jp/category/" + urllib.parse.quote("その他テクノロジー")
pages = [base, base + "/ranking", "https://tips.jp/", "https://tips.jp/category/" + urllib.parse.quote("ビジネス"), "https://tips.jp/category/" + urllib.parse.quote("マネー")]
arts = {}
out = {"pages": {}, "articles": [], "writers": {}}
for u in pages:
    try:
        b = get(u); hs = re.findall(r'(/u/[A-Za-z0-9_\-]+/a/[A-Za-z0-9_\-]+)', b)
        out["pages"][u] = {"n_links": len(set(hs)), "head": txt(b)[:200], "html_len": len(b)}
        for h in hs: arts.setdefault("https://tips.jp" + h, u)
    except Exception as e:
        out["pages"][u] = str(e)[:60]
    time.sleep(1.5)
for u, src in list(arts.items())[:70]:
    try:
        t = txt(get(u))
    except Exception as e:
        out["articles"].append({"url": u, "error": str(e)[:50]}); time.sleep(1.5); continue
    w = re.search(r"/u/([^/]+)/a/", u).group(1)
    a = {"url": u, "src": src.replace(base, "cat"), "writer": w}
    m = re.search(r"公開日：\s*([\d/]+)", t); a["published"] = m.group(1) if m else ""
    m = re.search(r"¥\s*([\d,]+)", t); a["price"] = m.group(1) if m else ""
    m = re.search(r"平均レビュースコア\s*([\d.]+)\s*\(\s*(\d+)件", t)
    a["review_score"], a["review_count"] = (m.group(1), int(m.group(2))) if m else ("", 0)
    m = re.search(r"人気ランキング\s*(\d+)位", t); a["ranking"] = m.group(1) if m else ""
    a["coupon_reviews"] = len(re.findall(r"クーポン利用", t)); a["has_paid_line"] = "有料" in t
    out["articles"].append(a); time.sleep(1.5)
for w in sorted({a["writer"] for a in out["articles"] if "writer" in a})[:50]:
    try:
        t = txt(get("https://tips.jp/u/" + w))
        d = {"head": t[:150]}
        for k, pat in [("followers", r"フォロワー\s*([\d,]+)"), ("articles", r"記事\s*([\d,]+)"), ("joined", r"(\d{4}/\d{1,2}/\d{1,2})\s*(?:から|登録)")]:
            m = re.search(pat, t); d[k] = m.group(1) if m else ""
        d["x_link"] = bool(re.search(r"twitter\.com|x\.com", t, re.I)); out["writers"][w] = d
    except Exception as e:
        out["writers"][w] = {"error": str(e)[:50]}
    time.sleep(1.5)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print({u[-25:]: (v["n_links"] if isinstance(v, dict) else v) for u, v in out["pages"].items()}, len(out["articles"]), len(out["writers"]))
