"""Public pages only: look for recommended service-image size text. No bot-check evasion; if blocked, report as unavailable. Usage: python3 coconala_image_probe.py OUT.json"""
import json, re, sys, time, urllib.request, html
URLS = ["https://coconala.com/guide/seller", "https://coconala.com/help", "https://help.coconala.com/hc/ja", "https://coconala.com/categories/6"]
out = {}
for u in URLS:
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (compatible; demand-research; low-rate)"})
        with urllib.request.urlopen(req, timeout=30) as r: b = r.read().decode("utf-8", "ignore"); st = r.status
    except Exception as e:
        out[u] = {"status": getattr(e, "code", 0), "error": str(e)[:80]}; time.sleep(2); continue
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", b)))
    sn = [t[max(0, m.start()-150): m.start()+250] for m in re.finditer(r"推奨サイズ|サービス画像|サムネイル|px|ピクセル", t)][:8]
    out[u] = {"status": st, "chars": len(t), "snippets": sn}; time.sleep(2)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print({k: (v.get("status"), len(v.get("snippets", []))) for k, v in out.items()})
