"""YouTube Help pages: YPP eligibility, reused/inauthentic content, altered/synthetic disclosure. Snippets only. Usage: python3 yt_policy_probe.py OUT.json"""
import json, re, sys, time, urllib.request, html
URLS = {"ypp_overview": "https://support.google.com/youtube/answer/72851?hl=ja", "ypp_requirements": "https://support.google.com/youtube/answer/72857?hl=ja", "reused_inauthentic": "https://support.google.com/youtube/answer/1311392?hl=ja", "altered_synthetic": "https://support.google.com/youtube/answer/14328491?hl=ja", "monetization_policies": "https://support.google.com/youtube/answer/1311392?hl=en"}
KW = r"登録者|再生|公開動画|1,?000|4,?000|3,?000|10,?000|AI|生成|合成|繰り返し|量産|オリジナル|reused|inauthentic|mass-produced|repetitive|synthetic|altered|disclos|開示"
out = {}
for k, u in URLS.items():
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (research; low-rate)", "Accept-Language": "ja,en"}), timeout=30); b = r.read().decode("utf-8", "ignore")
        t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
        sn = []
        for m in re.finditer(KW, t):
            s = t[max(0, m.start() - 90):m.end() + 230]
            if not any(s[:60] in x for x in sn): sn.append(s)
            if len(sn) >= 25: break
        out[k] = {"url": u, "status": r.status, "len": len(t), "snips": sn}
    except Exception as e:
        out[k] = {"url": u, "error": str(e)[:80]}
    time.sleep(2)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print({k: (v.get("len") or v.get("error")) for k, v in out.items()})
