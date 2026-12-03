"""決済・販売経路の規約(公開ページ)から、占い関連の記載の周辺だけを保存。3秒間隔・汎用UA。Usage: python3 pay_probe.py OUTDIR"""
import json, re, sys, time, html, os, datetime, urllib.request
UA = "fortune-research-bot/0.1 (public terms research)"
URLS = {
 "gumroad_api": "https://gumroad.com/api", "gumroad_ping": "https://gumroad.com/ping", "gumroad_help_api": "https://gumroad.com/help/article/280-create-application-api",
 "gumroad_license": "https://gumroad.com/help/article/76-license-keys", "gumroad_custom_fields": "https://gumroad.com/help/article/149-custom-fields",
 "gumroad_workflows": "https://gumroad.com/help/article/135-workflows", "gumroad_delivery": "https://gumroad.com/help/article/62-product-delivery",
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
        if k.startswith("gumroad") or hits: open(os.path.join(out, k + "_fulltext.txt"), "w").write(t[:200000]); full[k] = {"url": u, "chars": len(t), "hit_contexts": hits}
    except Exception as e:
        res[k] = {"url": u, "status": getattr(e, "code", 0), "error": str(e)[:100]}
    time.sleep(3)
res["observed_at"] = datetime.datetime.utcnow().isoformat() + "Z"
json.dump(full, open(os.path.join(out, "pay_terms_contexts.json"), "w"), ensure_ascii=False, indent=1)
json.dump(res, open(os.path.join(out, "summary.json"), "w"), ensure_ascii=False, indent=1); print(json.dumps(res, ensure_ascii=False)[:3500])
