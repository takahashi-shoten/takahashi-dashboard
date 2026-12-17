"""Public contents-market search + item pages (low volume, robots-checked). Records per item: id, title, price, sold/rating/date text fragments. Usage: python3 content_market_items.py OUT.json"""
import json, re, sys, time, urllib.parse, urllib.request
rb=""
try: rb=urllib.request.urlopen(urllib.request.Request("https://coconala.com/robots.txt",headers={"User-Agent":"Mozilla/5.0"}),timeout=30).read().decode("utf-8","ignore")
except Exception: pass
dis=[l for l in rb.splitlines() if l.lower().startswith("disallow") and ("contents_market" in l or "/contents" in l)]
out={"robots_disallow":dis,"items":[]}
if dis: json.dump(out,open(sys.argv[1],"w"),ensure_ascii=False,indent=1); sys.exit(0)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(user_agent="Mozilla/5.0 (non-commercial research; low volume)")
    links={}
    for kw in ["志望理由書","面接 想定質問"]:
        for extra in ["","&sort=new","&order=new"]:
            u="https://coconala.com/contents_market/search?keyword="+urllib.parse.quote(kw)+extra
            try:
                pg.goto(u,wait_until="networkidle",timeout=60000); time.sleep(2)
                hs=pg.eval_on_selector_all("a[href]","els=>els.map(e=>e.href)")
                ls=[h for h in hs if re.search(r"/contents_market/(pictures|contents|items)?/?[\w-]{8,}",h) and "search" not in h]
                out.setdefault("search_urls",{})[kw+extra]={"n_links":len(ls),"sample":ls[:3]}
                for h in ls: links.setdefault(h,kw)
            except Exception as e: out.setdefault("search_urls",{})[kw+extra]={"error":str(e)[:100]}
            time.sleep(2)
    out["n_unique_links"]=len(links)
    for h,kw in list(links.items())[:60]:
        try:
            pg.goto(h,wait_until="networkidle",timeout=60000); time.sleep(1.5)
            t=re.sub(r"\s+"," ",pg.inner_text("body"))
            out["items"].append({"url":h,"kw":kw,"text":t[:1500],"dates":re.findall(r"20\d\d[/.年-]\d{1,2}[/.月-]\d{1,2}",t)[:4],"sold":re.findall(r"(?:販売|購入|売れ)[^ ]{0,8}\s*\d[\d,]*",t)[:3]})
        except Exception as e: out["items"].append({"url":h,"error":str(e)[:100]})
        time.sleep(2.5)
    br.close()
json.dump(out,open(sys.argv[1],"w"),ensure_ascii=False,indent=1); print(out.get("search_urls"),len(out["items"]))
