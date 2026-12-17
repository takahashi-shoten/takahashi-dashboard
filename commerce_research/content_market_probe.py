"""Does Coconala have an auto-delivered digital-content market? Public pages only, 3s spacing. Finds links on the home page and a few probable endpoints, then samples listings (price, sales, ratings) for 志望理由書/自己PR. Usage: python3 content_market_probe.py OUT.json"""
import html, json, re, sys, time, urllib.parse, urllib.request
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (non-commercial research; low volume)", "Accept-Language": "ja"}), timeout=30) as r:
            return r.status, r.read().decode("utf-8", "ignore")
    except Exception as e:
        return getattr(e, "code", 0), ""
def tx(b): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
out = {}
st, b = get("https://coconala.com/"); time.sleep(3)
links = sorted(set(re.findall(r'href="(/[a-z_\-/]{3,40})"', b)))
out["home_status"] = st; out["home_links"] = links[:80]
cands = [l for l in links if re.search(r"content|market|digital|template|ebook|download", l)]
probe = list(dict.fromkeys(cands + ["/contents", "/content", "/market", "/digital_contents", "/templates"]))[:8]
out["probed"] = {}
for l in probe:
    s, bb = get("https://coconala.com" + l); time.sleep(3)
    t = tx(bb)
    out["probed"][l] = {"status": s, "chars": len(t), "head": t[:300], "ids": list(dict.fromkeys(re.findall(r"/(?:contents|content|market|services)/(\d{4,9})", bb)))[:10]}
for l in list(out["probed"]):
    if out["probed"][l]["status"] == 200 and len(out["probed"][l]["head"]) > 50:
        for kw in ["志望理由書", "自己PR"]:
            s, bb = get("https://coconala.com" + l + "?keyword=" + urllib.parse.quote(kw)); time.sleep(3)
            t = tx(bb)
            out["probed"][l]["search_" + kw] = {"status": s, "chars": len(t), "hits": re.findall(r"[\d,]{1,7}\s*件", t[:4000])[:4], "ids": list(dict.fromkeys(re.findall(r"/(?:contents|content|market)/(\d{4,9})", bb)))[:12], "head": t[:400]}
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print(st, links[:30], {k: (v["status"], len(v.get("ids", []))) for k, v in out["probed"].items()})
