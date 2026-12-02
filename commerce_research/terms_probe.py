"""Fetch PUBLIC terms/help pages of AI music tools and keep only keyword-context snippets (commercial use, ownership, copyright, plan). Stdlib; 2s spacing. Usage: python3 terms_probe.py OUT.json"""
import json, re, sys, time, urllib.request, html
URLS = {"suno_terms": "https://suno.com/terms", "suno_pricing": "https://suno.com/pricing", "suno_help_commercial": "https://help.suno.com/en/articles/2746945",
        "udio_terms": "https://www.udio.com/terms-of-service", "stableaudio_terms": "https://stableaudio.com/terms-of-service", "elevenlabs_terms": "https://elevenlabs.io/terms-of-use",
        "elevenlabs_music": "https://elevenlabs.io/music", "coconala_news_917": "https://coconala.com/news/917", "coconala_news_1340": "https://coconala.com/news/1340", "coconala_news_1354": "https://coconala.com/news/1354"}
KW = r"commercial|own(ed|ership)?\b|copyright|royalt|free plan|paid plan|subscri|non-commercial|license|商用|著作権|生成AI|AI生成|AI不使用|禁止|出品"
out = {}
for k, u in URLS.items():
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (compatible; demand-research; low-rate)"})
        with urllib.request.urlopen(req, timeout=25) as r: b = r.read().decode("utf-8", "ignore"); st = r.status
    except Exception as e:
        out[k] = {"url": u, "status": getattr(e, "code", 0), "error": str(e)[:100]}; time.sleep(2); continue
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
    snips, last = [], -999
    for m in re.finditer(KW, t, re.I):
        if m.start() - last < 350: continue
        last = m.start(); snips.append(t[max(0, m.start() - 160): m.start() + 340])
        if len(snips) >= 14: break
    out[k] = {"url": u, "status": st, "chars": len(t), "snippets": snips}
    time.sleep(2)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print({k: (v.get("status"), v.get("chars"), len(v.get("snippets", []))) for k, v in out.items()})
