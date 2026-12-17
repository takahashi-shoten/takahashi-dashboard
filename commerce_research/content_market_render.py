"""Render the public Coconala contents-market search page in a headless browser (the page is client-rendered) for 3-4 keywords, 1 page each, low volume. Skips if robots.txt disallows /contents_market. Stores card text only. Usage: python3 content_market_render.py OUT.json"""
import json, re, sys, time, urllib.parse, urllib.request
rb = ""
try:
    rb = urllib.request.urlopen(urllib.request.Request("https://coconala.com/robots.txt", headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read().decode("utf-8", "ignore")
except Exception as e:
    pass
dis = [l for l in rb.splitlines() if l.lower().startswith("disallow") and "contents_market" in l]
out = {"robots_disallow_contents_market": dis}
if dis:
    json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1); print("disallowed"); sys.exit(0)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.chromium.launch(); pg = br.new_page(user_agent="Mozilla/5.0 (non-commercial research; low volume)")
    for kw in ["志望理由書", "自己PR", "面接 想定質問", "ES 添削"]:
        u = "https://coconala.com/contents_market/search?keyword=" + urllib.parse.quote(kw)
        try:
            pg.goto(u, wait_until="networkidle", timeout=60000); time.sleep(3)
            txt = re.sub(r"\s+", " ", pg.inner_text("body"))
            out[kw] = {"chars": len(txt), "head": txt[:2500], "hits": re.findall(r"[\d,]{1,7}\s*件", txt[:3000])[:4]}
        except Exception as e:
            out[kw] = {"error": str(e)[:120]}
        time.sleep(3)
    br.close()
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print({k: (v.get("chars"), v.get("hits")) for k, v in out.items() if isinstance(v, dict)})
