"""Coconala contents market: link patterns + sample item pages (public, 3s spacing). Usage: python3 content_market_probe2.py OUT.json"""
import html, json, re, sys, time, urllib.parse, urllib.request
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (non-commercial research; low volume)", "Accept-Language": "ja"}), timeout=30) as r:
            return r.status, r.read().decode("utf-8", "ignore")
    except Exception as e:
        return getattr(e, "code", 0), ""
def tx(b): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
out = {}
st, b = get("https://coconala.com/contents_market"); time.sleep(3)
hrefs = sorted(set(re.findall(r'href="([^"]{3,120})"', b)))
out["hrefs_with_contents"] = [h for h in hrefs if "content" in h or "market" in h][:60]
out["json_urls"] = sorted(set(re.findall(r'https?://[^"\']*(?:api|graphql|contents)[^"\']{0,100}', b)))[:20]
item_links = [h for h in hrefs if re.search(r"/contents_market/(?:items?|detail|\d+)|/contents/\d+", h)][:6]
out["item_links"] = item_links
out["items"] = {}
for l in item_links:
    u = l if l.startswith("http") else "https://coconala.com" + l
    s, bb = get(u); time.sleep(3)
    t = tx(bb)
    out["items"][l] = {"status": s, "text": t[:700]}
# search endpoints guesses
for q in ["/contents_market/search?keyword=" + urllib.parse.quote("志望理由書"), "/contents_market/search?q=" + urllib.parse.quote("志望理由書")]:
    s, bb = get("https://coconala.com" + q); time.sleep(3)
    t = tx(bb)
    out.setdefault("search_guess", {})[q] = {"status": s, "chars": len(t), "text": t[:500], "hits": re.findall(r"[\d,]{1,7}\s*件", t[:3000])[:3]}
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print(len(hrefs), out["hrefs_with_contents"][:15], item_links[:3])
