"""QA -> revise loop with REAL reviewers (Claude web search + Gemini). Usage: python -m studio.revise_qa IN_SCRIPT OUT_DIR [max_rounds]
Each round: run_qa; if any reviewer asks for revision or claims are unverified, Claude rewrites the script (soften/cut, no new facts); repeat. Writes OUT_DIR/script.json + qa_round_N.json."""
import json
import shutil
import sys
from pathlib import Path

import anthropic

from . import brief as _brief, ledger, qa, script


def main(argv=None):
    argv = argv or sys.argv[1:]
    src, out = Path(argv[0]), Path(argv[1])
    rounds = int(argv[2]) if len(argv) > 2 else 2
    out.mkdir(parents=True, exist_ok=True)
    shutil.copy(src, out / "script.json")
    data = json.loads((out / "script.json").read_text(encoding="utf-8"))
    con = ledger.connect(":memory:")
    pid = _brief.create_project(con, {"genre": "history", "lang": "ja", "platform": "youtube"}, title=data["title_options"][0])
    client = anthropic.Anthropic()
    reviewers = [qa.WebClaudeReviewer(client), qa.GeminiReviewer()]
    summary = []
    for n in range(1, rounds + 2):
        res = qa.run_qa(out, "ja", reviewers)
        (out / f"qa_round_{n}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        issues = [i for r in res["reviews"] for i in r["issues"]]
        unv = res["unverified_claims"]
        summary.append({"round": n, "decision": res["decision"], "issues": len(issues), "unverified": len(unv), "reasons": res["reasons"]})
        print(f"round {n}: decision={res['decision']} issues={len(issues)} unverified={len(unv)} reasons={res['reasons']}", flush=True)
        if res["decision"] == "pass" or n > rounds:
            break
        extra = ["Do NOT add new facts. Fix each reviewer point by correcting, softening (とされる/と考えられる), labelling as the narrator's inference, or deleting the claim. "
                 "Title options, thumbnail_text, the closing narration and the description must not contradict the corrected facts (e.g. do not call it a 'morning' if the main event was in the afternoon)."]
        data = script.revise_with_feedback(con, client, pid, data, issues + extra, unv, "ja", chars_per_sec=5.5)
        (out / "script.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    costs = [dict(r) for r in con.execute("SELECT stage, provider, model, input_tokens, output_tokens, usd FROM costs WHERE project_id=?", (pid,))]
    (out / "claude_costs.json").write_text(json.dumps(costs, ensure_ascii=False, indent=1), encoding="utf-8")
    print("claude revise costs (usd):", round(sum(c["usd"] or 0 for c in costs), 4))
    return 0


if __name__ == "__main__":
    sys.exit(main())
