"""Fetch PUBLIC legal/terms pages relevant to an AI-operated self-service proofreading shop (Japan): payment provider restrictions, 特商法, 個人情報保護法, AI API data-use terms.
Keeps only keyword-context snippets (not full text). 2s spacing. Usage: python3 legal_probe.py OUT.json"""
import json, re, sys, time, urllib.request, html
URLS = {
 "stripe_restricted_en": "https://stripe.com/legal/restricted-businesses",
 "stripe_restricted_jp": "https://stripe.com/jp/legal/restricted-businesses",
 "stripe_jp_pricing": "https://stripe.com/jp/pricing",
 "stripe_payment_links": "https://stripe.com/jp/payments/payment-links",
 "paypal_aup_jp": "https://www.paypal.com/jp/webapps/mpp/ua/acceptableuse-full",
 "caa_tokusho_tsuhan": "https://www.caa.go.jp/policies/policy/consumer_transaction/specified_commercial_transactions/",
 "caa_tokusho_qa": "https://www.no-trouble.caa.go.jp/",
 "ppc_personalinfo": "https://www.ppc.go.jp/personalinfo/",
 "ppc_legal": "https://www.ppc.go.jp/personalinfo/legal/",
 "gemini_api_terms": "https://ai.google.dev/gemini-api/terms",
 "anthropic_commercial_terms": "https://www.anthropic.com/legal/commercial-terms",
 "anthropic_privacy_data": "https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training",
 "anthropic_aup": "https://www.anthropic.com/legal/aup",
 "github_pages_terms": "https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits",
}
KW = r"prohibit|restricted|not allowed|educational|tutoring|consult|coaching|professional services|digital goods|digital product|3\.6|3\.5%|手数料|本人確認|identity|business model|AI|artificial|training|train|commercial|personal data|personal information|disclos|請求|遅滞なく|住所|電話番号|氏名|表示|特定商取引|通信販売|クーリング|返品|個人情報|利用目的|第三者|委託|越境|外国|取得|not use|do not use|default|retention|Pages is not|commercial|SaaS|business"
out = {}
for k, u in URLS.items():
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (compatible; demand-research; low-rate)", "Accept-Language": "ja,en"})
        with urllib.request.urlopen(req, timeout=30) as r: b = r.read().decode("utf-8", "ignore"); st = r.status
    except Exception as e:
        out[k] = {"url": u, "status": getattr(e, "code", 0), "error": str(e)[:100]}; time.sleep(2); continue
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
    snips, last = [], -999
    for m in re.finditer(KW, t, re.I):
        if m.start() - last < 500: continue
        last = m.start(); snips.append(re.sub(r"\b(sk|pk|rk|whsec)_(test|live)?_?[A-Za-z0-9]{8,}", "[REDACTED-KEY]", t[max(0, m.start() - 200): m.start() + 450]))
        if len(snips) >= 22: break
    out[k] = {"url": u, "status": st, "chars": len(t), "snippets": snips}
    time.sleep(2)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print({k: (v.get("status"), v.get("chars"), len(v.get("snippets", []))) for k, v in out.items()})
