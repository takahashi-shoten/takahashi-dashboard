"""C-25 speech coaching: (1) Coconala public search pages if robots allow -> listing ids -> price/sales/rating via listing page; (2) public pages of AI speech coaches; (3) source/copyright pages of public speech corpora. Public pages only; no bot-check evasion. Usage: python3 speech_probe.py OUTDIR"""
import csv, html, json, os, re, sys, time, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from coconala_listing_probe import probe
import coconala_buyer_reviews as cbr
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
UA = "Mozilla/5.0 (compatible; demand-research; low-rate)"
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA, "Accept-Language": "ja,en"}), timeout=30) as r:
            return r.status, r.read().decode("utf-8", "ignore")
    except Exception as e:
        return getattr(e, "code", 0), ""
def text(b): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
res = {}
st, rb = get("https://coconala.com/robots.txt"); res["robots_status"] = st
res["robots_disallow"] = [l for l in rb.splitlines() if l.lower().startswith("disallow")][:60]
KW = ["スピーチ 添削", "結婚式 スピーチ 原稿", "挨拶 原稿 作成", "プレゼン 原稿 添削", "スピーチ 話し方 指導", "司会 台本", "弁論 スピーチ 原稿"]
ids = {}
for kw in KW:
    u = "https://coconala.com/search?keyword=" + urllib.parse.quote(kw)
    st, b = get(u); time.sleep(3)
    found = list(dict.fromkeys(re.findall(r"/services/(\d{5,9})", b)))[:25]
    res.setdefault("search", {})[kw] = {"status": st, "n_ids": len(found)}
    for i in found: ids.setdefault(i, kw)
rows = []
for i, kw in list(ids.items())[:60]:
    r = probe(i); r["kw"] = kw; rows.append(r); time.sleep(3)
keys = ["id", "kw", "status", "title", "price_first", "price_min", "rating", "rating_count", "sales_listing", "sales_seller_total", "closed"]
with open(f"{OUT}/speech_listings.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, keys); w.writeheader(); [w.writerow({k: r.get(k) for k in keys}) for r in rows]
top = sorted([r for r in rows if r.get("status") == "ok" and r.get("sales_listing")], key=lambda r: -r["sales_listing"])[:10]
rev = {}
for r in top:
    rev[r["id"]] = cbr.reviews(r["id"]); time.sleep(3)
json.dump(rev, open(f"{OUT}/speech_reviews.json", "w"), ensure_ascii=False, indent=1)
URLS = {"yoodli": "https://yoodli.ai/", "yoodli_pricing": "https://yoodli.ai/pricing", "orai": "https://orai.com/", "orai_pricing": "https://orai.com/pricing",
        "speeko": "https://www.speeko.co/", "ted_usage": "https://www.ted.com/about/our-organization/our-policies-terms/ted-talks-usage-policy",
        "americanrhetoric": "https://www.americanrhetoric.com/", "kantei_terms": "https://www.kantei.go.jp/jp/riyou.html",
        "wikisource_speeches": "https://en.wikisource.org/wiki/Category:Speeches", "loc_rights": "https://www.loc.gov/legal/",
        "usa_gov_copyright": "https://www.usa.gov/government-works", "youtube_api_tos": "https://developers.google.com/youtube/terms/api-services-terms-of-service"}
KWS = r"\$|/month|per month|free|pricing|plan|copyright|public domain|license|permission|non-commercial|NoDerivatives|著作権|利用|転載|引用|AI|coach|feedback|filler|pace"
pages = {}
for k, u in URLS.items():
    st, b = get(u); t = text(b); sn, last = [], -999
    for m in re.finditer(KWS, t, re.I):
        if m.start() - last < 400: continue
        last = m.start(); sn.append(re.sub(r"\b(sk|pk|rk|whsec)_[A-Za-z0-9_]{8,}", "[R]", t[max(0, m.start()-120): m.start()+330]))
        if len(sn) >= 14: break
    pages[k] = {"url": u, "status": st, "chars": len(t), "snippets": sn}; time.sleep(2)
res["pages"] = pages; res["n_listings"] = len(rows)
json.dump(res, open(f"{OUT}/speech_probe.json", "w"), ensure_ascii=False, indent=1)
print(res["robots_status"], res.get("search"), len(rows), {k: (v["status"], len(v["snippets"])) for k, v in pages.items()})
