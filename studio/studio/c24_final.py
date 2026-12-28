"""C-24d: build the 20-question set for review. Generate (flash) -> check (gemini-pro-latest + python) -> pick 20 usable. Output is written PLAINTEXT only to a temp path; the workflow encrypts it with the public cert (commerce_research/gd_pub.pem) and commits ONLY the ciphertext. Nothing about question text is printed."""
import json, sys
from pathlib import Path
from . import gemini
from .c24_explcheck import call, GEN, CHK, FIELDS, SAFE, ENV, vals


def main(plain_path, stats_path):
    import math
    gen = call(GEN, "応用情報技術者試験 午前レベルのオリジナル四択問題を48問、日本語で新規に作成してください(既存の過去問の流用は禁止)。分野: " + FIELDS + "。各分野をほぼ均等に。うち18問は計算問題(2進数変換、確率、期待値、SQL件数、待ち時間、稼働率、EVM、ROI等)で、各計算問題には正解の数値を計算する1行のPython式 calc を付けること(math, round, int, max, min, abs, sum, bin, Fractionのみ)。曖昧な定義(ROI等)は問題文で定義を明記。選択肢は4つ(ア〜エ)、正解は1つだけ、正解の位置はア〜エに均等に散らすこと。解説は150字以内で、なぜ正解か・他の選択肢がなぜ違うかを簡潔に。形式: [{\"id\":1,\"field\":\"..\",\"stem\":\"..\",\"choices\":{\"ア\":\"..\",\"イ\":\"..\",\"ウ\":\"..\",\"エ\":\"..\"},\"answer\":\"ア\",\"explanation\":\"..\",\"calc\":\"式または空文字\"}]", 1)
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
    pick = []
    while len(pick) < 20 and any(by.values()):
        for f in list(by):
            if by[f] and len(pick) < 20: pick.append(by[f].pop(0))
    for n, q in enumerate(pick, 1): q["no"] = n
    Path(plain_path).write_text(json.dumps(pick, ensure_ascii=False, indent=1), encoding="utf-8")
    json.dump({"generated": len(qs), "excluded": len(bad), "python_checked": chk, "python_eval_errors": ev, "picked": len(pick), "answer_position_counts": {a: sum(q["answer"] == a for q in pick) for a in "アイウエ"}, "calc_in_pick": sum(bool(q.get("calc")) for q in pick)}, open(stats_path, "w"), indent=1)
    print(len(qs), len(bad), len(pick))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
