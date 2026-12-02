"""AI占い子: 公開データの実取得(Actions上で実行)。Wikidata(CC0)の人物サンプルと、各社規約ページの該当箇所。
個人の私的データは扱わない。3秒間隔、汎用UA、公開ページのみ。Usage: python3 probe.py OUTDIR"""
import json, re, sys, time, html, urllib.request, urllib.parse, urllib.error, os
UA = "fortune-research-bot/0.1 (public-data research; contact via repository issues)"
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
def get(u, timeout=60):
    req = urllib.request.Request(u, headers={"User-Agent": UA, "Accept": "application/sparql-results+json, text/html"})
    with urllib.request.urlopen(req, timeout=timeout) as r: return r.status, r.read().decode("utf-8", "ignore")
# 1) Wikidata: R-1(事前登録 docs/projects/fortune_ai/research/PREREG_R1_2026-12-02.md)。日精度の生年月日のみ。群ごと最大1000件
GROUPS = {"actor": "Q33999", "athlete": "Q2066131", "scientist": "Q901"}
res = {"wikidata": {}}
for g, occ in GROUPS.items():
    Q = ("SELECT ?p ?dob ?prec WHERE { ?p wdt:P31 wd:Q5; wdt:P106 wd:%s; wdt:P27 wd:Q17; wdt:P569 ?dob. ?p p:P569/psv:P569/wikibase:timePrecision ?prec. "
         "FILTER(YEAR(?dob) >= 1850 && YEAR(?dob) < 2000) } LIMIT 2500") % occ  # 精度はPython側で11(日)のみに絞る
    try:
        for attempt in range(4):  # Wikidataは障害時に1分1リクエスト制限(429)。待って再試行
            try:
                st, b = get("https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(Q), 120); break
            except urllib.error.HTTPError as e:
                if e.code != 429 or attempt == 3: raise
                time.sleep(90)
        allr = json.loads(b)["results"]["bindings"]
        rows = [{"p": r["p"]["value"].rsplit("/", 1)[-1], "dob": r["dob"]["value"]} for r in allr if r["prec"]["value"] == "11"][:1000]
        res["wikidata"][g] = {"status": st, "raw_rows": len(allr), "rows": len(rows), "distinct_people": len({r["p"] for r in rows}), "license": "CC0"}
        json.dump(rows, open(os.path.join(out, "wd_%s.json" % g), "w"), ensure_ascii=False)
    except Exception as e:
        res["wikidata"][g] = {"error": str(e)[:200], "status": getattr(e, "code", 0)}
    time.sleep(90)
# 2) 規約ページ: キーワード周辺のみ保存
URLS = {  # 規約ページは前回確認済みのため今回は再取得しない
}
URLS_OLD = {
 "instagram_terms": "https://help.instagram.com/581066165581870", "instagram_community": "https://help.instagram.com/477434105621119",
 "tiktok_community": "https://www.tiktok.com/community-guidelines/ja-jp", "youtube_policies": "https://support.google.com/youtube/answer/2801973?hl=ja",
 "x_rules": "https://help.x.com/ja/rules-and-policies/x-rules", "stripe_prohibited_jp": "https://stripe.com/ja-jp/legal/restricted-businesses",
 "stripe_prohibited_en": "https://stripe.com/legal/restricted-businesses", "paypay_merchant": "https://paypay.ne.jp/guidelines/merchant/",
 "etsy_prohibited": "https://www.etsy.com/legal/prohibited", "etsy_creativity": "https://www.etsy.com/legal/creativity-standards",
 "caa_keihyo": "https://www.caa.go.jp/policies/policy/representation/fair_labeling/", "caa_tokusho": "https://www.no-trouble.caa.go.jp/",
 "ppc_apia": "https://www.ppc.go.jp/personalinfo/",
}
KW = r"占い|霊感|霊視|fortune|psychic|tarot|astrolog|divination|occult|AI|人工知能|生成|synthetic|disclos|label|ラベル|開示|定期|subscription|特定商取引|景品表示|優良誤認|有利誤認|個人情報"
pages = {}
for k, u in URLS.items():
    try:
        st, b = get(u, 40)
        t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
        sn, last = [], -999
        for m in re.finditer(KW, t, re.I):
            if m.start() - last < 400: continue
            last = m.start(); sn.append(t[max(0, m.start() - 150): m.start() + 350])
            if len(sn) >= 20: break
        pages[k] = {"url": u, "status": st, "chars": len(t), "snippets": sn}
        if k.startswith("stripe"): open(os.path.join(out, k + "_fulltext.txt"), "w").write(t)  # 出典として全文保存(公開規約)
    except Exception as e:
        pages[k] = {"url": u, "status": getattr(e, "code", 0), "error": str(e)[:120]}
    time.sleep(3)
res["terms"] = {k: {kk: (vv if kk != "snippets" else len(vv)) for kk, vv in v.items()} for k, v in pages.items()}
json.dump(pages, open(os.path.join(out, "terms_snippets.json"), "w"), ensure_ascii=False, indent=1)
import datetime; res["observed_at"] = datetime.datetime.utcnow().isoformat() + "Z"
json.dump(res, open(os.path.join(out, "summary.json"), "w"), ensure_ascii=False, indent=1); print(json.dumps(res, ensure_ascii=False)[:3000])
