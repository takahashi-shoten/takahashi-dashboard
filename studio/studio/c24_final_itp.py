"""C-24e: ITパスポート-level set (20 q, area-balanced, <=8 calc). Same pipeline as c24_final (gen flash -> gemini-pro-latest solve+judge + python), plaintext only to a temp path; the workflow encrypts it. Needs GEMINI_API_KEY."""
import json, sys
from pathlib import Path
from . import gemini
from .c24_explcheck import call, GEN, CHK, SAFE, ENV, vals

AREAS = "ストラテジ系(企業活動・経営戦略・システム戦略・法務・会計)、マネジメント系(プロジェクト・サービスマネジメント・システム監査)、テクノロジ系(基礎理論・コンピュータ・ネットワーク・セキュリティ・データベース・開発技術)"


def main(plain_path, stats_path):
    gen = call(GEN, "ITパスポート試験レベルのオリジナル四択問題を56問、日本語で新規に作成してください(既存の過去問の流用は禁止)。分野と field 値: " + AREAS + "。field は『ストラテジ』『マネジメント』『テクノロジ』のいずれかにし、3分野をほぼ均等に。うち12問のみ計算問題(割合・稼働率・2進数・損益分岐点・待ち時間など)で、各計算問題には正解の数値を計算する1行のPython式 calc を付けること(math, round, int, max, min, abs, sum, bin, Fractionのみ)。残りは用語・概念・法令・制度・セキュリティ事例の問題で calc は空文字。法令・制度は一般に広く知られた安定した内容に限り、改正で変わりやすい細部や数値は避けること。選択肢は4つ(ア〜エ)、正解は1つだけ、正解の位置は均等に散らすこと。解説は150字以内で、なぜ正解か・他の選択肢がなぜ違うかを簡潔に。形式: [{\"id\":1,\"field\":\"..\",\"stem\":\"..\",\"choices\":{\"ア\":\"..\",\"イ\":\"..\",\"ウ\":\"..\",\"エ\":\"..\"},\"answer\":\"ア\",\"explanation\":\"..\",\"calc\":\"式または空文字\"}]", 1)
    qs = [q for q in gen if isinstance(q, dict) and q.get("choices") and q.get("answer") in "アイウエ"]
    bad = set(); chk = ev = 0
    for q in qs:
        if q.get("calc"):
            try:
                v = float(eval(q["calc"], SAFE, dict(ENV))); chk += 1
                if not any(abs(v - c) <= max(1e-6, 0.006 * abs(v)) for c in vals(q["choices"][q["answer"]])): bad.add(q["id"])
            except Exception:
                ev += 1
    solve = call(CHK, "次の四択問題すべてに、自分で解いて正解の記号だけをJSONで答えてください。形式: [{\"id\":1,\"a\":\"ア\"}]\n" + json.dumps([{"id": q["id"], "stem": q["stem"], "choices": q["choices"]} for q in qs], ensure_ascii=False))
    sm = {int(x["id"]): x["a"] for x in solve if "id" in x}
    bad |= {q["id"] for q in qs if sm.get(q["id"]) != q["answer"]}
    judge = call(CHK, "あなたは厳格な試験問題の査読者です。各問題を必ず自分で解いてから、問題・示された正解・解説を照合し、ambiguous(正解が一意でない・定義が曖昧)、answer_wrong、explanation_error(解説の事実・計算の誤りや不適切な説明)を判定してJSONで返してください。形式: [{\"id\":1,\"ambiguous\":false,\"answer_wrong\":false,\"explanation_error\":false,\"reason\":\"\"}]\n" + json.dumps(qs, ensure_ascii=False))
    for x in judge:
        if x.get("ambiguous") or x.get("answer_wrong") or x.get("explanation_error"): bad.add(int(x["id"]))
    good = [q for q in qs if q["id"] not in bad]
    by = {}
    for q in good: by.setdefault(q["field"], []).append(q)
    pick = []; ncalc = 0
    while len(pick) < 20 and any(by.values()):
        for f in list(by):
            while by[f] and len(pick) < 20:
                q = by[f].pop(0)
                if q.get("calc") and ncalc >= 8: continue
                pick.append(q); ncalc += bool(q.get("calc")); break
    for n, q in enumerate(pick, 1): q["no"] = n
    Path(plain_path).write_text(json.dumps(pick, ensure_ascii=False, indent=1), encoding="utf-8")
    json.dump({"generated": len(qs), "excluded": len(bad), "python_checked": chk, "python_eval_errors": ev, "picked": len(pick), "calc_in_pick": ncalc, "fields": {f: sum(q["field"] == f for q in pick) for f in {q["field"] for q in pick}}, "answer_position_counts": {a: sum(q["answer"] == a for q in pick) for a in "アイウエ"}}, open(stats_path, "w"), ensure_ascii=False, indent=1)
    print(len(qs), len(bad), len(pick))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
