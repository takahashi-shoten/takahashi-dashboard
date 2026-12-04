"""決済・販売経路の規約(公開ページ)から、占い関連の記載の周辺だけを保存。3秒間隔・汎用UA。Usage: python3 pay_probe.py OUTDIR"""
import json, re, sys, time, html, os, datetime, urllib.request
UA = "fortune-research-bot/0.1 (public terms research)"
URLS = {
 "coconala_contents_top": "https://coconala.com/contents", "coconala_contents_guide": "https://coconala.com/pages/guide_contents", "coconala_contents_sell": "https://coconala.com/pages/guide_contents_sell",
 "coconala_guide_top": "https://coconala.com/pages/guide", "coconala_guide_sell": "https://coconala.com/pages/guide_sell", "coconala_qa": "https://coconala.com/pages/faq",
 "coconala_guide_rule_links": "https://coconala.com/pages/guide_rule", "coconala_news_top": "https://coconala.com/news",
}
KW = r"create a product|products?/create|POST /products|webhook|ping|custom field|license|workflow|API|占い|占術|霊視|霊感|霊能|スピリチュアル|祈祷|呪|psychic|fortune|tarot|astrolog|horoscope|divination|occult|spiritual|clairvoy"
out = sys.argv[1]; os.makedirs(out, exist_ok=True); res = {}; full = {}
for k, u in URLS.items():
    try:
        req = urllib.request.Request(u, headers={"User-Agent": UA, "Accept-Language": "ja,en"})
        with urllib.request.urlopen(req, timeout=40) as r: b = r.read().decode("utf-8", "ignore"); st = r.status
        t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
        links = sorted({h for h in re.findall(r'href="([^"]+)"', b) if re.search(r"content|guide|faq|help|rule|fee|price", h, re.I)})[:80]
        if k.startswith("coconala"): open(os.path.join(out, k + "_links.txt"), "w").write("\n".join(links))
        hits, last = [], -999
        for m in re.finditer(KW, t, re.I):
            if m.start() - last < 300: continue
            last = m.start(); hits.append(t[max(0, m.start() - 300): m.start() + 300])
            if len(hits) >= 30: break
        res[k] = {"url": u, "status": st, "chars": len(t), "hits": len(hits)}
        if k.startswith("coconala") or hits: open(os.path.join(out, k + "_fulltext.txt"), "w").write(t[:200000]); full[k] = {"url": u, "chars": len(t), "hit_contexts": hits}
    except Exception as e:
        res[k] = {"url": u, "status": getattr(e, "code", 0), "error": str(e)[:100]}
    time.sleep(3)
res["observed_at"] = datetime.datetime.utcnow().isoformat() + "Z"
json.dump(full, open(os.path.join(out, "pay_terms_contexts.json"), "w"), ensure_ascii=False, indent=1)
json.dump(res, open(os.path.join(out, "summary.json"), "w"), ensure_ascii=False, indent=1); print(json.dumps(res, ensure_ascii=False)[:3500])
