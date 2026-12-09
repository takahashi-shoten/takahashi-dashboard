"""(v2: also records our position within the first search page) C-12 improvement diagnosis: top search results (same keywords buyers use) vs our listing. PUBLIC pages only, 3s spacing, no logins.
Stores facts + short text snippets (not full copies) and image stats (no third-party images are committed).
Usage: python3 improve_probe.py OUTDIR OWN_ID"""
import html, io, json, os, re, subprocess, sys, time, urllib.parse, urllib.request
OUT, OWN = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
UA = "Mozilla/5.0 (non-commercial research; low volume)"
def get(u, binary=False):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA, "Accept-Language": "ja"}), timeout=30) as r:
            b = r.read(); return r.status, (b if binary else b.decode("utf-8", "ignore"))
    except Exception as e:
        return getattr(e, "code", 0), (b"" if binary else "")
def text(b): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
def n(s): return int(s.replace(",", "")) if s else None
KW = ["志望理由書 添削", "面接 添削", "ES 添削"]
ranked = {}
own_pos = {}
n_found = {}
for kw in KW:
    st, b = get("https://coconala.com/search?keyword=" + urllib.parse.quote(kw)); time.sleep(3)
    full = list(dict.fromkeys(re.findall(r"/services/(\d{5,9})", b)))
    own_pos[kw] = (full.index(OWN) + 1) if OWN in full else None
    n_found[kw] = len(full)
    ids = full[:10]
    ranked[kw] = ids
ids_all = list(dict.fromkeys([OWN] + [i for v in ranked.values() for i in v]))
try:
    from PIL import Image
except Exception:
    Image = None
ocr_ok = False
try:
    subprocess.run(["tesseract", "--list-langs"], capture_output=True, text=True, check=True); ocr_ok = True
except Exception:
    pass
res = []
for i in ids_all:
    st, b = get(f"https://coconala.com/services/{i}"); time.sleep(3)
    if st != 200 or len(b) < 5000:
        res.append({"id": i, "status": st}); continue
    tx = text(b)
    title = html.unescape(re.sub(r"\s*\|\s*ココナラ.*$", "", (re.search(r"<title>(.*?)</title>", b, re.S) or [None, ""])[1])).strip()
    og = (re.search(r'property="og:image"\s+content="([^"]+)"', b) or re.search(r'content="([^"]+)"\s+property="og:image"', b) or [None, None])[1]
    m = re.search(r"評価\s*([\d.]+|-)\s*(?:\((\d[\d,]*)\))?\s*販売実績\s*(\d[\d,]*)\s*件", tx)
    tot = re.search(r"総販売実績[：:]\s*(\d[\d,]*)\s*件", tx)
    prices = [int(x) for x in re.findall(r'"price"\s*:\s*(\d{3,7})', b)]
    dl = re.search(r"お届け日数\s*([^ ]+ ?[^ ]*)", tx)
    k = tx.find("総販売実績")
    seller = tx[max(0, k - 160): k + 20] if k >= 0 else ""
    d = {"id": i, "status": st, "title": title[:100], "prices": sorted(set(prices))[:8], "rating": m.group(1) if m else None, "rating_count": n(m.group(2)) if m else None,
         "sales": n(m.group(3)) if m else None, "seller_total": n(tot.group(1)) if tot else None, "delivery": dl.group(1)[:20] if dl else None,
         "seller_block": seller, "style_use": (tx[tx.find("提供形式"): tx.find("提供形式") + 140] if "提供形式" in tx else ""),
         "desc_chars": (tx.find("購入時のお願い") - tx.find("サービス内容")) if ("購入時のお願い" in tx and "サービス内容" in tx) else None,
         "og_image": og, "has_free_word": bool(re.search(r"無料", tx[:3000])), "keywords": [kw for kw, v in ranked.items() if i in v], "rank": {kw: v.index(i) + 1 for kw, v in ranked.items() if i in v}}
    if og:
        s2, img = get(og, binary=True); time.sleep(1)
        if s2 == 200 and Image:
            try:
                im = Image.open(io.BytesIO(img)).convert("RGB"); d["img_size"] = im.size
                sm = im.resize((1, 1)); d["img_mean_rgb"] = sm.getpixel((0, 0))
                if ocr_ok:
                    p = os.path.join(OUT, f"_tmp_{i}.png"); im.save(p)
                    o = subprocess.run(["tesseract", p, "-", "-l", "jpn", "--psm", "6"], capture_output=True, text=True, timeout=60).stdout
                    d["thumb_ocr"] = re.sub(r"\s+", " ", o).strip()[:200]; os.remove(p)
            except Exception as e:
                d["img_err"] = str(e)[:80]
    res.append(d)
json.dump({"own_rank_in_first_page": own_pos, "ids_found_per_keyword": n_found, "ranked": ranked, "own": OWN, "ocr": ocr_ok, "listings": res}, open(f"{OUT}/improve.json", "w"), ensure_ascii=False, indent=1)
print(len(res), ocr_ok)
