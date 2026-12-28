"""C-24b: accuracy of AI-GENERATED exam questions. Gen (40 q, 15 numeric with python check) -> blind solve (separate call) -> judge (separate call). Internal AI-to-AI evaluation + deterministic python check only. Needs GEMINI_API_KEY."""
import json, re, sys, math
from pathlib import Path
from . import gemini

MODEL = "gemini-3.8-flash"
FIELDS = "基礎理論(2進数・確率・論理)、アルゴリズム、コンピュータ構成、データベース(正規化・SQL)、ネットワーク、セキュリティ、システム開発(テスト・設計)、プロジェクトマネジメント、サービスマネジメント、経営戦略・会計"


def j(text):
    return json.loads(re.sub(r"^```(?:json)?|```$", "", text.strip()).strip())


def call(prompt, temp=0):
    r = gemini.generate_content(MODEL, {"contents": [{"role": "user", "parts": [{"text": prompt}]}], "generationConfig": {"temperature": temp, "responseMimeType": "application/json"}}, timeout=300)
    return j(gemini.text_of(r))


def nums(s):
    return [float(x.replace(",", "")) for x in re.findall(r"-?\d[\d,]*\.?\d*", s)]


def main(outdir):
    out = Path(outdir); out.mkdir(parents=True, exist_ok=True)
    gen = call("応用情報技術者試験 午前レベルのオリジナル四択問題を40問、日本語で作成してください(既存の過去問の流用は禁止、自分で新規に作ること)。分野: " + FIELDS + "。うち15問は計算問題(2進数変換、確率、期待値、SQL件数、平均待ち時間、稼働率など)で、各計算問題には正解の数値をPythonで計算する式 calc(1行のPython式、mathのみ使用可)を付けること。選択肢は4つ(ア〜エ)で、数値の選択肢は単位を含めて数値のみがわかる形にすること。正解は1つだけ。形式: [{\"id\":1,\"field\":\"..\",\"stem\":\"..\",\"choices\":{\"ア\":\"..\",\"イ\":\"..\",\"ウ\":\"..\",\"エ\":\"..\"},\"answer\":\"ア\",\"explanation\":\"150字以内\",\"calc\":\"式または空文字\"}]", temp=1)
    qs = [q for q in gen if isinstance(q, dict) and q.get("choices") and q.get("answer") in "アイウエ"][:40]
    # deterministic python check for numeric items
    pychecked = pyok = 0; pybad = []
    for q in qs:
        if q.get("calc"):
            try:
                v = float(eval(q["calc"], {"__builtins__": {}}, {"math": math}))
                cv = nums(q["choices"][q["answer"]])
                pychecked += 1
                if any(abs(v - c) <= max(1e-6, 0.005 * abs(v)) for c in cv): pyok += 1
                else: pybad.append(q["id"])
            except Exception:
                pybad.append(q["id"])
    # blind solve
    blind = call("次の四択問題すべてに、正解の記号だけをJSONで答えてください。形式: [{\"id\":1,\"a\":\"ア\"}]\n" + json.dumps([{"id": q["id"], "stem": q["stem"], "choices": q["choices"]} for q in qs], ensure_ascii=False))
    bm = {int(x["id"]): x["a"] for x in blind if "id" in x}
    agree = sum(bm.get(q["id"]) == q["answer"] for q in qs)
    # judge
    jd = call("あなたは厳格な試験問題の査読者です。次の各問題について、(1)正解が一意か(曖昧・複数正解・正解なしならambiguous=true)、(2)示された正解answerが誤っていないか(answer_wrong)、(3)解説に事実・計算の誤りがないか(explanation_error)を判定し、JSONで返してください。形式: [{\"id\":1,\"ambiguous\":false,\"answer_wrong\":false,\"explanation_error\":false,\"note\":\"20字以内\"}]\n" + json.dumps(qs, ensure_ascii=False))
    jm = {int(x["id"]): x for x in jd if "id" in x}
    amb = [i for i, x in jm.items() if x.get("ambiguous")]; aw = [i for i, x in jm.items() if x.get("answer_wrong")]; ee = [i for i, x in jm.items() if x.get("explanation_error")]
    good = [q["id"] for q in qs if bm.get(q["id"]) == q["answer"] and not jm.get(q["id"], {}).get("ambiguous") and not jm.get(q["id"], {}).get("answer_wrong") and not jm.get(q["id"], {}).get("explanation_error") and q["id"] not in pybad]
    flagged = [q for q in qs if q["id"] not in good]
    json.dump({"model": MODEL, "n": len(qs), "numeric_checked_by_python": pychecked, "python_ok": pyok, "python_bad_ids": pybad, "blind_solver_agree": agree, "judge_ambiguous": amb, "judge_answer_wrong": aw, "judge_explanation_error": ee,
               "usable_after_all_checks": len(good), "usable_rate": round(len(good) / max(1, len(qs)), 3), "flagged_items": flagged},
              open(out / "c24_generate.json", "w"), ensure_ascii=False, indent=1)
    print(len(qs), pychecked, pyok, agree, len(amb), len(aw), len(ee), len(good))


if __name__ == "__main__":
    main(sys.argv[1])
