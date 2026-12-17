"""決済・販売経路の規約(公開ページ)から、占い関連の記載の周辺だけを保存。3秒間隔・汎用UA。Usage: python3 pay_probe.py OUTDIR"""
import json, re, sys, time, html, os, datetime, urllib.request
UA = "fortune-research-bot/0.1 (public terms research)"
URLS = {
 "coconala_help_top": "https://help.coconala.com/hc/ja",
 "coconala_help_art_21120044955801": "https://help.coconala.com/hc/ja/articles/21120044955801",
 "coconala_help_art_218177948": "https://help.coconala.com/hc/ja/articles/218177948",
 "coconala_help_art_218179888": "https://help.coconala.com/hc/ja/articles/218179888",
 "coconala_help_art_218721047": "https://help.coconala.com/hc/ja/articles/218721047",
 "coconala_help_art_218723027": "https://help.coconala.com/hc/ja/articles/218723027",
 "coconala_help_art_360020727554": "https://help.coconala.com/hc/ja/articles/360020727554",
 "coconala_help_art_360020926253": "https://help.coconala.com/hc/ja/articles/360020926253",
 "coconala_help_art_900005474606": "https://help.coconala.com/hc/ja/articles/900005474606",
 "coconala_help_sec_360001513854": "https://help.coconala.com/hc/ja/sections/360001513854",
 "coconala_help_sec_360001538473": "https://help.coconala.com/hc/ja/sections/360001538473",
 "coconala_help_sec_360001538593": "https://help.coconala.com/hc/ja/sections/360001538593",
 "coconala_help_sec_360001538613": "https://help.coconala.com/hc/ja/sections/360001538613",
 "coconala_cm_search_uranai": "https://coconala.com/contents_market/search?content_kind=pdf&keyword=%E5%8D%A0%E3%81%84",
 "coconala_cm_search_shichusuimei": "https://coconala.com/contents_market/search?content_kind=pdf&keyword=%E5%9B%9B%E6%9F%B1%E6%8E%A8%E5%91%BD",
 "coconala_cm_search_tarot": "https://coconala.com/contents_market/search?content_kind=pdf&keyword=%E3%82%BF%E3%83%AD%E3%83%83%E3%83%88",
 "coconala_cm_search_seiza": "https://coconala.com/contents_market/search?content_kind=pdf&keyword=%E6%98%9F%E5%BA%A7",
 "coconala_cm_search_suhi": "https://coconala.com/contents_market/search?content_kind=pdf&keyword=%E6%95%B0%E7%A7%98%E8%A1%93",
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
        if k.startswith("coconala") or k.startswith("gemini") or hits: open(os.path.join(out, k + "_fulltext.txt"), "w").write(t[:200000]); full[k] = {"url": u, "chars": len(t), "hit_contexts": hits}
    except Exception as e:
        res[k] = {"url": u, "status": getattr(e, "code", 0), "error": str(e)[:100]}
    time.sleep(3)
res["observed_at"] = datetime.datetime.utcnow().isoformat() + "Z"
json.dump(full, open(os.path.join(out, "pay_terms_contexts.json"), "w"), ensure_ascii=False, indent=1)
json.dump(res, open(os.path.join(out, "summary.json"), "w"), ensure_ascii=False, indent=1); print(json.dumps(res, ensure_ascii=False)[:3500])
