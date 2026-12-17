"""Public terms/fee/AI-policy pages of digital-content sale platforms (note, Gumroad, BOOTH, Brain, Tips). Snippets only; bot-checks are reported, never evaded. Usage: python3 seller_terms_probe.py OUT.json"""
import json, re, sys, time, urllib.request, html
URLS = ["https://terms.help-note.com/hc/ja", "https://note.com/terms", "https://www.help-note.com/hc/ja/articles/360000419861", "https://note.com/info/n/n4d8a3c8f8a0e",
        "https://gumroad.com/terms", "https://gumroad.com/pricing", "https://help.gumroad.com/article/66-gumroads-fees", "https://gumroad.com/prohibited",
        "https://booth.pm/ja/terms", "https://booth.pm/ja/fee", "https://help.booth.pm/hc/ja",
        "https://brain-market.com/terms", "https://tips.jp/terms"]
KW = r"AI|生成|自動|禁止|手数料|本人確認|API|プログラム|ボット|bot|automat|fee|%|prohibit|identity|verification"
out = []
for u in URLS:
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (research; low-rate)", "Accept-Language": "ja,en"}), timeout=30)
        b = r.read().decode("utf-8", "ignore"); st = r.status
    except Exception as e:
        out.append({"url": u, "error": str(e)[:100]}); time.sleep(2); continue
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
    sn = []
    for m in re.finditer(KW, t):
        s = t[max(0, m.start() - 60):m.end() + 140]
        if not any(s[:50] in x for x in sn): sn.append(s)
        if len(sn) >= 14: break
    out.append({"url": u, "status": st, "len": len(t), "bot_check": bool(re.search(r"captcha|robot|Just a moment|アクセスが集中|bot", t[:600], re.I)), "snips": sn})
    time.sleep(2)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print([(o["url"][-28:], o.get("status"), o.get("len"), o.get("error")) for o in out])
