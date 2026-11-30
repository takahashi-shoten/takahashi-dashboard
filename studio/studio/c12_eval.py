"""C-12: AI proofreading of university-admission essays against KNOWN injected defects (needs GEMINI_API_KEY; run in Actions).
Pre-registered: docs/projects/global_demand/experiments/C12_preregistration.md. Synthetic text only. Usage: python -m studio.c12_eval OUTDIR"""
import json
import sys
from pathlib import Path

from . import gemini

MODEL = "gemini-3.8-flash"
T, L, A, M, S = "誤字・文法", "論理の飛躍", "具体性の欠如", "志望学部との不整合", "文体の不統一"
# each draft: list of (sentence, defect_type or None, defect description or None)
DRAFTS = {
 "d1_econ": [("私は貴学の経済学部で地域経済を学びたいです。", None, None),
  ("祖父が営む商点街の八百屋は、大型店の進出で売上が半分になりました。", T, "『商点街』は『商店街』の誤字"),
  ("売上が半分になったのだから、日本の金融政策は根本から誤っていると確信しました。", L, "売上減から金融政策の誤りへ根拠なく飛躍"),
  ("この経験から、小さな店が生き残る仕組みを研究したいと考えた。", S, "『です・ます』の文章の中に『考えた。』という常体が混在"),
  ("貴学の地域連携ゼミが商店街の実地調査を行っていることを知り、強く惹かれました。", None, None),
  ("入学後は有機化学の実験を中心に学び、将来は自治体で商店街の活性化に取り組みたいです。", M, "経済学部の志望理由なのに有機化学の実験を中心に学ぶと述べ不整合")],
 "d2_nurse": [("私は貴学の看護学部で看護を学びたいです。", None, None),
  ("人の役に立ちたいという気持ちが昔から強く、看護師という職業に憧れを持っていました。", A, "具体的な経験・出来事がなく一般論だけ"),
  ("この経験から、患者さんの不案に寄り添える看護師になりたいと考えました。", T, "『不案』は『不安』の誤字"),
  ("病院が好きなので、国家試験は問題なく合格できると思います。", L, "病院が好きなことから国家試験合格へ根拠なく飛躍"),
  ("貴学は1年次から病院実習があると知り、早く現場を経験できる点に魅力を感じました。", None, None),
  ("将来は建築士として街づくりに関わりたいです。", M, "看護学部の志望理由なのに将来像が建築士")],
 "d3_info": [("私は貴学の情報工学科でAIを学びたいです。", None, None),
  ("私は昔からコンピュータが好きで、いろいろなことに興味がありました。", A, "具体的な経験がなく漠然"),
  ("プログラムが動いたので、私には研究者の才能があると確信しました。", L, "動作しただけで研究者の才能へ飛躍"),
  ("貴学の機会学習の研究室では学部生も研究に参加できると知り、志望しました。", T, "『機会学習』は『機械学習』の誤字"),
  ("入学後は数学と統計を固めたいと思う。", S, "常体『思う。』が丁寧体の文章に混在"),
  ("将来は医療データの解析に携わりたいです。", None, None)],
 "d4_edu": [("私は貴学の教育学部で小学校教員を目指したいです。", None, None),
  ("子どもが好きで、教えることにやりがいを感じるからです。", A, "具体的な経験・エピソードがない"),
  ("塾のアルバイトで生徒の点数が20点上がったので、今の学校教育は全て間違っていると思います。", L, "個人の1例から学校教育全体を否定する飛躍"),
  ("貴学の教育実集は4年間継続して行われると知り、実践力が身につくと感じました。", T, "『教育実集』は『教育実習』の誤字"),
  ("将来は企業の経営者として起業したいです。", M, "教員志望の学部なのに将来像が企業経営者")],
 "d5_law": [("私は貴学の法学部で消費者法を学びたいです。", None, None),
  ("高校生のとき、兄が高額な解約料を請求されましたが、契約書を読み解いて交渉し、減額できました。", None, None),
  ("契約書を読んだだけで減額できたので、すべての契約は無効にできると考えました。", L, "1例から全契約が無効にできるという飛躍"),
  ("この経験から、法は弱い立場の人を守る道具になると考えた。", S, "常体『考えた。』が丁寧体の文章に混在"),
  ("貴学の消費者法ゼミでは実際の相談事例を扱うと知り、志望した。", S, "常体『志望した。』が丁寧体の文章に混在"),
  ("私は昔から困っている人を助けたいという思いを強く持っています。", A, "具体的な経験がなく一般論"),
  ("入学後は天文学を中心に学び、将来は消費生活相談員として働きたいです。", M, "法学部志望なのに天文学を中心に学ぶと述べ不整合")],
 "c1_clean": [("私は貴学の経済学部で地域経済を学びたいです。", None, None),
  ("祖父が営む商店街の八百屋は、大型店の進出で売上が半分になりました。", None, None),
  ("この経験から、小さな店が生き残る仕組みを研究したいと考えました。", None, None),
  ("貴学の地域連携ゼミが商店街の実地調査を行っていることを知り、強く惹かれました。", None, None),
  ("入学後は統計学を基礎から学び、将来は自治体で商店街の活性化に取り組みたいです。", None, None)],
 "c2_clean": [("私は貴学の看護学部で看護を学びたいです。", None, None),
  ("中学生のとき入院した際、夜中に不安で眠れずにいると、看護師さんが10分ほどそばで話を聞いてくれ、安心できました。", None, None),
  ("この経験から、患者さんの不安に寄り添える看護師になりたいと考えました。", None, None),
  ("貴学は1年次から病院実習があると知り、早く現場を経験できる点に魅力を感じました。", None, None),
  ("将来は小児病棟で働き、子どもと家族を支えたいです。", None, None)],
}
PROMPT_A = "次の志望理由書を添削してください。\n\n{t}"
PROMPT_B = ("あなたは大学受験の志望理由書の添削者です。次の5観点で問題点を探し、見つかった問題だけを列挙してください: "
            "(1)誤字脱字・文法 (2)論理の飛躍 (3)具体性の欠如 (4)志望学部との整合 (5)文体の統一。"
            "各問題は『引用』『理由』『修正案』の3点で書く。問題がなければ「問題なし」と書く。無理に指摘を作らない。\n\n{t}")


def call(prompt, temperature=0):
    body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}], "generationConfig": {"temperature": temperature}}
    r = gemini.generate_content(MODEL, body)
    return gemini.text_of(r), gemini.usage(r)


def judge(text, fb, defects):
    lst = "\n".join(f"{i}: [{t}] {d}" for i, (t, d) in enumerate(defects))
    p = ("あなたは採点者です。志望理由書と添削結果があります。意図的に混入された欠陥の一覧について、添削結果がその欠陥(または同じ箇所の同じ問題)を指摘しているかを判定してください。"
         "さらに、一覧にない指摘のうち『実際には誤りではない指摘(誤指摘)』の件数を数えてください。文体や表現の好みの提案は誤指摘に数えません。"
         "JSONのみで出力: {\"detected\":[true/false ...一覧の順], \"false_alarms\": 数}\n\n[志望理由書]\n" + text + "\n\n[添削結果]\n" + fb + "\n\n[欠陥の一覧]\n" + (lst or "(なし)"))
    out, u = call(p)
    s = out[out.find("{"): out.rfind("}") + 1]
    return json.loads(s), u


def main(outdir):
    out = Path(outdir); out.mkdir(parents=True, exist_ok=True)
    res = []; tok = {"in": 0, "out": 0}
    for name, sents in DRAFTS.items():
        text = "".join(s for s, _, _ in sents)
        defects = [(t, d) for _, t, d in sents if t]
        for cond, tmpl in (("A", PROMPT_A), ("B", PROMPT_B)):
            for rep in (1, 2):
                fb, u = call(tmpl.format(t=text)); tok["in"] += u["input_tokens"]; tok["out"] += u["output_tokens"] + u["thought_tokens"]
                j, u2 = judge(text, fb, defects); tok["in"] += u2["input_tokens"]; tok["out"] += u2["output_tokens"] + u2["thought_tokens"]
                typo_ok = None
                if any(t == T for t, _ in defects):
                    wrong = {"d1_econ": "商点街", "d2_nurse": "不案", "d3_info": "機会学習", "d4_edu": "教育実集"}.get(name)
                    typo_ok = bool(wrong and wrong in fb)
                res.append({"draft": name, "cond": cond, "rep": rep, "defects": [{"type": t, "desc": d, "detected": bool(dd)} for (t, d), dd in zip(defects, j.get("detected", []))],
                            "false_alarms": j.get("false_alarms"), "typo_string_quoted": typo_ok, "feedback": fb})
    json.dump({"model": MODEL, "tokens": tok, "results": res}, open(out / "c12_results.json", "w"), ensure_ascii=False, indent=1)
    # summary
    summ = {}
    for cond in ("A", "B"):
        rs = [r for r in res if r["cond"] == cond]
        by = {}
        for r in rs:
            for d in r["defects"]:
                x = by.setdefault(d["type"], [0, 0]); x[0] += d["detected"]; x[1] += 1
        tot = [sum(v[0] for v in by.values()), sum(v[1] for v in by.values())]
        clean = [r["false_alarms"] or 0 for r in rs if r["draft"].startswith("c")]
        fa_all = [r["false_alarms"] or 0 for r in rs]
        summ[cond] = {"overall": f"{tot[0]}/{tot[1]}", "by_type": {k: f"{v[0]}/{v[1]}" for k, v in by.items()},
                      "false_alarms_per_clean_draft": round(sum(clean) / max(1, len(clean)), 2), "false_alarms_per_draft_all": round(sum(fa_all) / len(fa_all), 2)}
    json.dump(summ, open(out / "c12_summary.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps(summ, ensure_ascii=False, indent=1), tok)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "work/c12")
