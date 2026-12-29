"""C-24c: generated questions + explanations checked by a DIFFERENT model (gemini-pro-latest) and python. Aggregates only (no question text saved). Needs GEMINI_API_KEY."""
import json, math, re, sys
from fractions import Fraction
from pathlib import Path
from . import gemini

GEN = "gemini-3.8-flash"; CHK = "gemini-pro-latest"
FIELDS = "基礎理論(2進数・確率・論理)、アルゴリズム、コンピュータ構成、データベース(正規化・SQL)、ネットワーク、セキュリティ、システム開発(テスト・設計)、プロジェクトマネジメント、サービスマネジメント、経営戦略・会計"
SAFE = {"__builtins__": {}}
ENV = {"math": math, "round": round, "int": int, "float": float, "max": max, "min": min, "abs": abs, "sum": sum, "bin": bin, "pow": pow, "len": len, "range": range, "Fraction": Fraction}


def j(t):
    return json.loads(re.sub(r"^```(?:json)?|```$", "", t.strip()).strip())


def call(model, prompt, temp=0):
    r = gemini.generate_content(model, {"contents": [{"role": "user", "parts": [{"text": prompt}]}], "generationConfig": {"temperature": temp, "responseMimeType": "application/json"}}, timeout=420)
    return j(gemini.text_of(r))


def vals(s):
    out = []
    for a, b in re.findall(r"(\d+)\s*/\s*(\d+)", s):
        out.append(int(a) / int(b))
    out += [float(x.replace(",", "")) for x in re.findall(r"-?\d[\d,]*\.?\d*", s)]
    return out


def main(outdir):
    out = Path(outdir); out.mkdir(parents=True, exist_ok=True)
    gen = call(GEN, "応用情報技術者試験 午前レベルのオリジナル四択問題を40問、日本語で新規に作成してください(既存の過去問の流用は禁止)。分野: " + FIELDS + "。うち15問は計算問題(2進数変換、確率、期待値、SQL件数、平均待ち時間、稼働率、EVM、ROIなど)で、各計算問題には正解の数値を計算する1行のPython式 calc を付けること(math, round, int, max, min, abs, sum, bin, Fractionのみ使用可)。曖昧な定義(ROI等)は問題文で定義を明記すること。選択肢は4つ(ア〜エ)、正解は1つだけ。形式: [{\"id\":1,\"field\":\"..\",\"stem\":\"..\",\"choices\":{\"ア\":\"..\",\"イ\":\"..\",\"ウ\":\"..\",\"エ\":\"..\"},\"answer\":\"ア\",\"explanation\":\"150字以内\",\"calc\":\"式または空文字\"}]", 1)
    qs = [q for q in gen if isinstance(q, dict) and q.get("choices") and q.get("answer") in "アイウエ"][:40]
    py_checked = py_bad = 0; py_err = []; py_mis = []
    for q in qs:
        if q.get("calc"):
            try:
                v = float(eval(q["calc"], SAFE, dict(ENV)))
            except Exception:
                py_err.append(q["id"]); continue
            py_checked += 1
            if not any(abs(v - c) <= max(1e-6, 0.006 * abs(v)) for c in vals(q["choices"][q["answer"]])):
                py_bad += 1; py_mis.append(q["id"])
    solve = call(CHK, "次の四択問題すべてに、自分で解いて正解の記号だけをJSONで答えてください。形式: [{\"id\":1,\"a\":\"ア\"}]\n" + json.dumps([{"id": q["id"], "stem": q["stem"], "choices": q["choices"]} for q in qs], ensure_ascii=False))
    sm = {int(x["id"]): x["a"] for x in solve if "id" in x}
    agree = sum(sm.get(q["id"]) == q["answer"] for q in qs)
    judge = call(CHK, "あなたは厳格な試験問題の査読者です。各問題を必ず自分で解いてから、問題・示された正解 answer・解説 explanation を照合し、(1)ambiguous: 正解が一意でない・定義が曖昧・正解なし (2)answer_wrong: 示された正解が誤り (3)explanation_error: 解説に事実や計算の誤り・不適切な説明がある、を判定してJSONで返してください。形式: [{\"id\":1,\"ambiguous\":false,\"answer_wrong\":false,\"explanation_error\":false,\"reason\":\"問題があれば30字以内\"}]\n" + json.dumps(qs, ensure_ascii=False))
    jm = {int(x["id"]): x for x in judge if "id" in x}
    amb = sorted(i for i, x in jm.items() if x.get("ambiguous")); aw = sorted(i for i, x in jm.items() if x.get("answer_wrong")); ee = sorted(i for i, x in jm.items() if x.get("explanation_error"))
    bad = set(amb) | set(aw) | set(ee) | set(py_mis) | {q["id"] for q in qs if sm.get(q["id"]) != q["answer"]}
    usable = [q["id"] for q in qs if q["id"] not in bad]
    json.dump({"gen_model": GEN, "check_model": CHK, "n": len(qs), "python_checked": py_checked, "python_mismatch": py_mis, "python_eval_error_ids": py_err, "checker_solve_agree": agree,
               "judge_ambiguous": amb, "judge_answer_wrong": aw, "judge_explanation_error": ee, "judge_reasons": {str(i): jm[i].get("reason", "") for i in sorted(set(amb) | set(aw) | set(ee)) if i in jm},
               "usable_after_exclusion": len(usable), "usable_ids": usable}, open(out / "c24_explcheck.json", "w"), ensure_ascii=False, indent=1)
    print(len(qs), py_checked, py_mis, py_err, agree, amb, aw, ee, len(usable))


if __name__ == "__main__":
    main(sys.argv[1])
