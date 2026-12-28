"""Tips public pages: category list and what an article page exposes publicly (views/sales counts). Usage: python3 tips_cat_probe.py OUT.json"""
import json, re, sys, time, urllib.request, urllib.parse, html
UA = {"User-Agent": "Mozilla/5.0 (research; low-rate)", "Accept-Language": "ja"}
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read().decode("utf-8", "ignore")
def txt(b): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
out = {}
home = get("https://tips.jp/")
cats = {}
for h, a in re.findall(r'<a[^>]+href="([^"]*/category/[^"/]+)"[^>]*>(.*?)</a>', home, flags=re.S):
    cats[urllib.parse.unquote(h)] = re.sub(r"<[^>]+>", "", a).strip()[:30]
out["categories_home"] = cats
time.sleep(1.5)
for u in ["https://tips.jp/category", "https://tips.jp/categories"]:
    try:
        b = get(u); c2 = {urllib.parse.unquote(h): re.sub(r"<[^>]+>", "", a).strip()[:30] for h, a in re.findall(r'<a[^>]+href="([^"]*/category/[^"/]+)"[^>]*>(.*?)</a>', b, flags=re.S)}
        out["categories_" + u[-10:]] = c2
    except Exception as e:
        out["categories_" + u[-10:]] = str(e)[:60]
    time.sleep(1.5)
arts = []
for h in re.findall(r'href="(/u/[^"/]+/a/[^"]+)"', home)[:3]:
    arts.append("https://tips.jp" + h)
for u in arts[:3] or ["https://tips.jp/u/note1/a/ai-consulting"]:
    try:
        b = get(u); t = txt(b)
        i = t.find("有料"); out.setdefault("articles", []).append({"url": u, "head": t[:900], "stats_hint": [t[max(0, m.start() - 30):m.end() + 40] for m in re.finditer(r"閲覧|PV|ビュー|購入者|販売数|件購入|人が購入|いいね|スキ|レビュー", t)][:8]})
    except Exception as e:
        out.setdefault("articles", []).append({"url": u, "error": str(e)[:60]})
    time.sleep(1.5)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print(len(cats), [len(v) if isinstance(v, dict) else v for k, v in out.items() if k.startswith("categ")])
