"""Tips (tips.jp) writer terms/guide pages: look for AI-generated-content policy, fees, identity checks. Public pages only; bot-checks reported, not evaded. Usage: python3 tips_terms_probe.py OUT.json"""
import json, re, sys, time, urllib.request, urllib.parse, html
UA = {"User-Agent": "Mozilla/5.0 (research; low-rate)", "Accept-Language": "ja"}
def get(u):
    r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30); return r.read().decode("utf-8", "ignore")
def txt(b): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
base = "https://tips.jp/"
out = {"links": [], "pages": []}
seen = set()
queue = ["https://tips.jp/terms", "https://tips.jp/"]
cand = []
for u in queue:
    try:
        b = get(u)
    except Exception as e:
        out["pages"].append({"url": u, "error": str(e)[:80]}); continue
    for h, a in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', b, flags=re.S):
        t = re.sub(r"<[^>]+>", "", a).strip()[:40]
        if re.search(r"規約|ガイド|ヘルプ|よくある|利用|ライター|FAQ|ポリシー|AI", t + h):
            full = urllib.parse.urljoin(u, h.replace("&amp;", "&"))
            if full.startswith("https://tips.jp") or "tips" in full:
                cand.append((t, full))
    time.sleep(1.5)
uniq = []
for t, f in cand:
    if f not in seen: seen.add(f); uniq.append((t, f))
out["links"] = uniq[:40]
KW = r"AI|生成|人工知能|機械的|自動生成|ChatGPT|手数料|本人確認|審査|禁止|未完成|二次"
for t, f in uniq[:14]:
    try:
        b = get(f)
    except Exception as e:
        out["pages"].append({"url": f, "label": t, "error": str(e)[:80]}); time.sleep(1.5); continue
    x = txt(b); sn = []
    for m in re.finditer(KW, x):
        s = x[max(0, m.start() - 50):m.end() + 130]
        if not any(s[:40] in y for y in sn): sn.append(s)
        if len(sn) >= 16: break
    out["pages"].append({"url": f, "label": t, "len": len(x), "ai_mentions": len(re.findall(r"AI|生成AI|人工知能|ChatGPT", x)), "snips": sn})
    time.sleep(1.5)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print(len(uniq), [(p["url"][-30:], p.get("ai_mentions"), p.get("error")) for p in out["pages"]])
