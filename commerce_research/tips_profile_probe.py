"""Tips writer profile pages (public): first 700 chars of text for a few writers whose recent articles hold a category ranking, to see what is publicly shown (join date, followers, sales, X link). Usage: python3 tips_profile_probe.py OUT.json"""
import json, re, sys, time, urllib.request, html
UA = {"User-Agent": "Mozilla/5.0 (research; low-rate)", "Accept-Language": "ja"}
out = {}
for w in ["Ukyoo03", "ichigoholic", "Kanae", "sedora_f", "ruricosmic", "miracle111", "ai-shikaku"]:
    try:
        b = urllib.request.urlopen(urllib.request.Request("https://tips.jp/u/" + w, headers=UA), timeout=30).read().decode("utf-8", "ignore")
        t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
        out[w] = {"len": len(t), "head": t[:700], "has_x": bool(re.search(r"twitter\.com/|x\.com/", b))}
    except Exception as e:
        out[w] = {"error": str(e)[:60]}
    time.sleep(1.5)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print({k: v.get("len") or v.get("error") for k, v in out.items()})
