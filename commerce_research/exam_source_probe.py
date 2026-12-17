"""Check public source + usage terms of IPA past exam questions (IT Passport). Public pages only, snippets only. Usage: python3 exam_source_probe.py OUT.json"""
import json, re, sys, time, urllib.request, html
URLS = ["https://www.ipa.go.jp/","https://www.ipa.go.jp/about/policy/index.html","https://www.ipa.go.jp/about/website/index.html","https://www.ipa.go.jp/shiken/mondai-kaiotu/index.html", "https://www.ipa.go.jp/shiken/mondai-kaiotu/2024r06.html", "https://www.ipa.go.jp/terms/index.html", "https://www.ipa.go.jp/shiken/copyright.html", "https://www.ipa.go.jp/shiken/index.html", "https://www.ipa.go.jp/shiken/kubun/ip.html"]
out = []
for u in URLS:
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (research; low-rate)"}), timeout=30)
        b = r.read().decode("utf-8", "ignore"); st = r.status
    except Exception as e:
        out.append({"url": u, "error": str(e)[:100]}); time.sleep(2); continue
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
    sn = [t[max(0, m.start()-80):m.end()+220] for m in re.finditer(r"転載|複製|著作権|二次利用|無断|利用規約", t)][:8]
    links = [(re.sub(r"<[^>]+>","",a).strip()[:30],h) for h,a in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', b, flags=re.S) if re.search(r"規約|ポリシー|著作権|利用|転載", re.sub(r"<[^>]+>","",a))][:10]
    pdfs = sorted(set(re.findall(r'href="([^"]+\.pdf)"', b)))[:12]
    out.append({"url": u, "status": st, "len": len(t), "snips": sn, "pdfs": pdfs, "links": links})
    time.sleep(2)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print([(o["url"][-30:], o.get("status"), len(o.get("snips", [])), len(o.get("pdfs", []))) for o in out])
