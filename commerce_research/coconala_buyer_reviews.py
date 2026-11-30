"""Extract the PUBLIC buyer-review excerpts shown on Coconala listing pages (robots allow /services/ID). Low volume (3s). Stores ONLY buyer text (<=220 chars), no names/dates/seller replies.
Usage: python3 coconala_buyer_reviews.py OUT.json ID [ID...]"""
import json, re, html, subprocess, sys, time
def reviews(i):
    t = subprocess.run(["curl", "-sS", "-m", "25", "-L", "-A", "Mozilla/5.0 (non-commercial research; low volume)", f"https://coconala.com/services/{i}"], capture_output=True, text=True).stdout
    txt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S))))
    k = txt.find("高評価のレビュー")
    if k < 0: return None
    seg = txt[k + 8: k + 9000]
    seg = seg.replace("すべての評価・感想をみる", "")
    # each review: <attr> <period>前 <buyer text> (...|もっと見る) 出品者からの返信 <seller text>
    out = []
    for m in re.finditer(r"(?:匿名|男性|女性|[^ ]{1,8}) (?:見積り相談 )?(?:\d+(?:ヶ月|年|日|週間)前|[0-9]+か月前) (.{5,600}?)(?: もっと見る| 出品者からの返信)", seg):
        b = m.group(1).strip()
        if len(b) >= 5: out.append(b[:220])
    return out
if __name__ == "__main__":
    out, ids = sys.argv[1], sys.argv[2:]
    res = {}
    for i in ids:
        res[i] = reviews(i); time.sleep(3)
    json.dump(res, open(out, "w"), ensure_ascii=False, indent=1)
    print({k: (None if v is None else len(v)) for k, v in res.items()})
