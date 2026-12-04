"""ココナラ占い上位のレビュー抜粋(購入者の公開文・高評価のみ)を、語彙規則で『払う理由』に分類(決定的・費用0円)。Usage: python3 reviews_analysis.py IN.json OUT.json"""
import json, re, sys, collections
R = {
 "人への信頼・的中": r"当たる|当たっ|当たり|的中|視えて|見えて|言い当て|ズバリ|その通り|間違いない|確実|視ていただ|視て頂|霊視",
 "傾聴・寄り添い(対話)": r"寄り添|聞いて|聴いて|話を聞|聞いてくださ|優しい|温かい|心温まる|汲んで|受け止め",
 "継続・リピート": r"リピ|いつも|毎回|また(お願い|相談)|何度|今回も|この度も|再び|久しぶり",
 "先生・人への呼びかけ": r"先生",
 "安心・気持ちの軽さ": r"安心|楽になっ|軽くなっ|落ち着|スッキリ|すっきり|ホッと|救われ|癒|前向き|元気が出|勇気|気持ちが楽",
 "納得・気づき": r"納得|腑に落|しっくり|なるほど|気づ|気付|新しい視点|視点|盲点",
 "具体的な助言・丁寧さ": r"アドバイス|対策|具体的|分かりやすい|わかりやすい|詳しく|ボリューム|細かく|丁寧",
 "速さ・納期": r"早い|迅速|スピーディ|すぐに|素早|半日|即日",
 "儀式性・エネルギー": r"祈祷|浄化|お祓い|ヒーリング|エネルギー|施術|護符|儀式|除霊|波動",
 "占術の根拠(ホロスコープ等)": r"ホロスコープ|四柱|数秘|タロット|カード|星",
 "代替の言及(AI・無料・自分で)": r"AI|ＡＩ|ChatGPT|無料|自分で調べ|ネットで",
}
data = json.load(open(sys.argv[1])); rows = []
for lid, v in data.items():
    for t in (v["reviews"] or []): rows.append({"id": lid, "price": v["price_min"], "sales": v["sales_listing"], "text": t})
def tag(t): return [k for k, p in R.items() if re.search(p, t)]
cnt = collections.Counter(); by_price = {"<=1000": collections.Counter(), ">1000": collections.Counter()}; n_price = collections.Counter()
for r in rows:
    tg = tag(r["text"]); r["tags"] = tg; b = "<=1000" if r["price"] <= 1000 else ">1000"; n_price[b] += 1
    for k in tg: cnt[k] += 1; by_price[b][k] += 1
out = {"listings": len(data), "listings_with_reviews": sum(1 for v in data.values() if v["reviews"]), "review_excerpts": len(rows), "counts": cnt.most_common(), "n_by_price": dict(n_price),
       "by_price": {b: c.most_common() for b, c in by_price.items()}, "untagged": sum(1 for r in rows if not r["tags"]),
       "examples": {k: [r["text"][:150] for r in rows if k in r["tags"]][:3] for k in R}}
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
print(out["review_excerpts"], out["counts"]); print(out["n_by_price"], {b: c.most_common(4) for b, c in by_price.items()}); print("tag無し", out["untagged"])
