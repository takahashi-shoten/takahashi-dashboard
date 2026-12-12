"""Breadcrumb/category + visible tag-like fields of top listings vs ours (public pages, 3s spacing). Usage: python3 category_probe.py OUT.json ID [ID...]"""
import html, json, re, sys, time, urllib.request
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (non-commercial research; low volume)"}), timeout=30) as r:
            return r.read().decode("utf-8", "ignore")
    except Exception:
        return ""
out = {}
for i in sys.argv[2:]:
    b = get(f"https://coconala.com/services/{i}"); time.sleep(3)
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", b, flags=re.S))))
    k = t.find("ホーム")
    crumb = t[k: k + 140] if k >= 0 else ""
    tags = re.findall(r'"(?:keyword|keywords|tag|tags|tagName)"\s*:\s*("[^"]{1,40}"|\[[^\]]{0,200}\])', b)[:6]
    cat = re.findall(r'"(?:categoryName|category_name|subCategoryName)"\s*:\s*"([^"]{1,40})"', b)[:6]
    out[i] = {"crumb": crumb, "json_tags": tags, "json_cats": cat, "len": len(b)}
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print({k: v["crumb"][:60] for k, v in out.items()})
