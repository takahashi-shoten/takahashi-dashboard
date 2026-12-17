"""Search-result cards (public search pages, robots allow /search?keyword=). 1 request per page, 3s spacing, pages 1-3 per keyword. Stores text windows around each /services/ID link (card text), plus any total-count text. Usage: python3 search_cards_probe.py OUT.json"""
import html, json, re, sys, time, urllib.parse, urllib.request
KW = ["志望理由書 添削", "ES 添削", "自己PR 添削"]
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (non-commercial research; low volume)", "Accept-Language": "ja"}), timeout=30) as r:
            return r.status, r.read().decode("utf-8", "ignore")
    except Exception as e:
        return getattr(e, "code", 0), ""
out = {}
for kw in KW:
    pages = []
    for pg in (1, 2, 3):
        u = "https://coconala.com/search?keyword=" + urllib.parse.quote(kw) + ("" if pg == 1 else f"&page={pg}")
        st, b = get(u); time.sleep(3)
        txt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
        total = re.findall(r"[\d,]{1,7}\s*件", txt[:4000])[:5]
        cards = []
        for m in re.finditer(r'/services/(\d{5,9})', b):
            i = m.group(1)
            if any(c["id"] == i for c in cards): continue
            seg = b[m.start(): m.start() + 1800]
            t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", seg, flags=re.S)))).strip()
            cards.append({"id": i, "text": t[:300]})
        pages.append({"page": pg, "status": st, "chars": len(txt), "total_hits": total, "n_cards": len(cards), "cards": cards})
    out[kw] = pages
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print({k: [(p["page"], p["status"], p["n_cards"], p["total_hits"][:2]) for p in v] for k, v in out.items()})
