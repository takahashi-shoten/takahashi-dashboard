"""Scan public Tips help-center articles (ids 1..260, 1s spacing) and keep text of those about review/guidelines/fees/MCP/AI/payout/identity. Public pages only. Usage: python3 tips_help_scan.py OUT.json"""
import json, re, sys, time, urllib.request, urllib.parse, html
UA = {"User-Agent": "Mozilla/5.0 (research; low-rate)", "Accept-Language": "ja"}
KEEP = r"審査|ガイドライン|手数料|MCP|AI|生成|本人|出金|振込|公開|禁止|自動|API|SMS|認証|規約"
out = {"titles": {}, "kept": {}}
for i in [16, 88, 187, 214]:
    try:
        b = urllib.request.urlopen(urllib.request.Request(f"https://tips.jp/help/articles/{i}", headers=UA), timeout=20).read().decode("utf-8", "ignore")
    except Exception as e:
        time.sleep(1); continue
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
    m = re.search(r"<title>(.*?)</title>", b, re.S); title = (m.group(1) if m else "")[:60].strip()
    out["titles"][i] = title
    if re.search(KEEP, title):
        k = t.find("最終更新日"); out["kept"][i] = {"title": title, "text": t[max(0, k - 20):k + 2600] if k >= 0 else t[:2600]}
    time.sleep(1)
extra = {}
for i in [16, 88]:
    b = urllib.request.urlopen(urllib.request.Request(f"https://tips.jp/help/articles/{i}", headers=UA), timeout=20).read().decode("utf-8", "ignore")
    for h, a in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', b, flags=re.S):
        lab = re.sub(r"<[^>]+>", "", a).strip()
        if re.search(r"ガイドライン|スコア|ライター利用規約", lab): extra[lab[:30]] = urllib.parse.urljoin("https://tips.jp/", h)
out["guide_links"] = extra
out["guide_pages"] = {}
for lab, u in list(extra.items())[:6]:
    try:
        x = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25).read().decode("utf-8", "ignore")
        t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", x, flags=re.S))))
        sn = [t[max(0, m.start() - 80):m.end() + 200] for m in re.finditer(r"AI|生成|自動生成|ChatGPT|機械", t)][:12]
        out["guide_pages"][lab] = {"url": u, "len": len(t), "snips": sn, "head": t[:600]}
    except Exception as e:
        out["guide_pages"][lab] = {"url": u, "error": str(e)[:80]}
    time.sleep(1.5)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print(len(out["titles"]), len(out["kept"]))
