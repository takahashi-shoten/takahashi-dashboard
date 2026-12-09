"""C-12 acquisition design probe. Public pages only, low rate, no bot-check evasion, no logins.
(1) Coconala competitor listings (志望理由書 添削): price/sales/rating + whether the listing page text mentions SNS (X/Twitter/Instagram/TikTok/YouTube/LINE) or off-platform links.
(2) Official terms/policy pages of X, Instagram/Meta, TikTok, YouTube, Coconala public rule pages; keyword snippets only.
(3) Public statistics pages on teens' SNS use (best-effort).
Usage: python3 acquisition_probe.py OUTDIR"""
import csv, html, json, os, re, sys, time, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from coconala_listing_probe import probe
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
UA = "Mozilla/5.0 (compatible; demand-research; low-rate)"
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA, "Accept-Language": "ja,en"}), timeout=30) as r:
            return r.status, r.read().decode("utf-8", "ignore")
    except Exception as e:
        return getattr(e, "code", 0), ""
def text(b): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
# (1)
ids = {}
for kw in ["志望理由書 添削", "自己PR 添削", "小論文 添削 総合型選抜"]:
    st, b = get("https://coconala.com/search?keyword=" + urllib.parse.quote(kw)); time.sleep(3)
    for i in list(dict.fromkeys(re.findall(r"/services/(\d{5,9})", b)))[:20]: ids.setdefault(i, kw)
rows = []
SNS = r"Twitter|ツイッター|X\(旧|Ｘ|Instagram|インスタ|TikTok|ティックトック|YouTube|ユーチューブ|LINE|公式LINE|note\.com|ブログ|twitter\.com|x\.com/|instagram\.com"
for i, kw in list(ids.items())[:40]:
    r = probe(i); r["kw"] = kw
    t = subprocess_text = None
    try:
        req = urllib.request.Request(f"https://coconala.com/services/{i}", headers={"User-Agent": "Mozilla/5.0 (non-commercial research; low volume)"})
        b = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
        tx = text(b)
        hits = sorted(set(m.group(0) for m in re.finditer(SNS, tx)))
        r["sns_mentions"] = "|".join(hits)[:120]
        r["links_in_html"] = "|".join(sorted(set(re.findall(r"https?://(?:www\.)?(?:twitter\.com|x\.com|instagram\.com|tiktok\.com|youtube\.com|lin\.ee|note\.com)[^\"'\s<]{0,40}", b))))[:200]
    except Exception as e:
        r["sns_mentions"] = "ERR"
    rows.append(r); time.sleep(3)
keys = ["id", "kw", "status", "title", "price_min", "rating", "rating_count", "sales_listing", "sales_seller_total", "closed", "sns_mentions", "links_in_html"]
with open(f"{OUT}/competitors.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, keys); w.writeheader(); [w.writerow({k: r.get(k) for k in keys}) for r in rows]
# (2)
URLS = {
 "x_rules": "https://help.x.com/en/rules-and-policies/x-rules", "x_automation": "https://help.x.com/en/rules-and-policies/x-automation",
 "x_ai_content": "https://help.x.com/en/rules-and-policies/authenticity", "x_terms": "https://x.com/en/tos",
 "insta_terms": "https://help.instagram.com/581066165581870", "insta_guidelines": "https://help.instagram.com/477434105621119",
 "meta_ai_label": "https://transparency.meta.com/policies/community-standards/manipulated-media/",
 "tiktok_community": "https://www.tiktok.com/community-guidelines/en", "tiktok_terms": "https://www.tiktok.com/legal/page/row/terms-of-service/en",
 "tiktok_ai_label": "https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content",
 "youtube_altered": "https://support.google.com/youtube/answer/14328491", "youtube_spam": "https://support.google.com/youtube/answer/2801973",
 "coconala_terms": "https://coconala.com/terms", "coconala_guide_seller": "https://coconala.com/guidelines", "coconala_prohibited": "https://coconala.com/rules/prohibited",
 "coconala_sns": "https://coconala.com/help/sns",
 "soumu_media": "https://www.soumu.go.jp/main_sosiki/joho_tsusin/eng/pressrelease/2024/6/20240626_1.html",
 "cfa_minors": "https://www.cfa.go.jp/policies/youth-environment/",
}
KW = r"automat|bot|spam|AI|generated|synthetic|label|disclos|under 13|under 18|minor|age|promot|advertis|commercial|link|自動|宣伝|広告|外部|SNS|未成年|ステマ|表示|禁止|利用"
pages = {}
for k, u in URLS.items():
    st, b = get(u); t = text(b); sn, last = [], -999
    for m in re.finditer(KW, t, re.I):
        if m.start() - last < 450: continue
        last = m.start(); sn.append(t[max(0, m.start()-120): m.start()+330])
        if len(sn) >= 12: break
    pages[k] = {"url": u, "status": st, "chars": len(t), "snippets": sn}; time.sleep(2)
json.dump({"pages": pages, "n_competitors": len(rows)}, open(f"{OUT}/terms.json", "w"), ensure_ascii=False, indent=1)
print(len(rows), {k: (v["status"], len(v["snippets"])) for k, v in pages.items()})
