"""決済・販売経路の規約(公開ページ)から、占い関連の記載の周辺だけを保存。3秒間隔・汎用UA。Usage: python3 pay_probe.py OUTDIR"""
import json, re, sys, time, html, os, datetime, urllib.request
UA = "fortune-research-bot/0.1 (public terms research)"
URLS = {
 "coconala_news_237": "https://coconala.com/news/237", "coconala_news_917": "https://coconala.com/news/917", "coconala_news_1340": "https://coconala.com/news/1340", "coconala_news_1354": "https://coconala.com/news/1354",
 "coconala_guide_rule": "https://coconala.com/pages/guide_rule", "coconala_terms_user": "https://coconala.com/pages/terms_user",
 "coconala_fee": "https://coconala.com/pages/fee", "coconala_guide_seller": "https://coconala.com/pages/guide_seller", "coconala_help_top": "https://coconala.zendesk.com/hc/ja",
 "coconala_guide_digital": "https://coconala.com/pages/guide_digital", "coconala_guide_price": "https://coconala.com/pages/guide_price",
}
KW = r"create a product|products?/create|POST /products|webhook|ping|custom field|license|workflow|API|占い|占術|霊視|霊感|霊能|スピリチュアル|祈祷|呪|psychic|fortune|tarot|astrolog|horoscope|divination|occult|spiritual|clairvoy"
out = sys.argv[1]; os.makedirs(out, exist_ok=True); res = {}; full = {}
for k, u in URLS.items():
    try:
        req = urllib.request.Request(u, headers={"User-Agent": UA, "Accept-Language": "ja,en"})
        with urllib.request.urlopen(req, timeout=40) as r: b = r.read().decode("utf-8", "ignore"); st = r.status
        t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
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
