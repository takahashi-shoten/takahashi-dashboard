"""Gemini-only QA of one or more scripts (no Anthropic key needed). Usage: python -m studio.qa_gemini LABEL=PATH [LABEL=PATH ...]
Two Gemini models with Google Search; writes work/qa_gemini/<LABEL>.json and prints a summary. NOT two independent vendors (labelled single-vendor)."""
import json
import sys
from pathlib import Path

from . import qa

MODELS = ["gemini-pro-latest", "gemini-3.8-flash"]


def main(argv=None):
    argv = argv or sys.argv[1:]
    out = Path(__file__).resolve().parent.parent / "work" / "qa_gemini"
    out.mkdir(parents=True, exist_ok=True)
    for a in argv:
        label, path = a.split("=", 1)
        script = json.loads(Path(path).read_text(encoding="utf-8"))
        findings = qa.rule_checks(script, "ja")
        reviews = []
        for m in MODELS:
            try:
                reviews.append(qa.GeminiReviewer(model=m).review(script, "ja"))
            except Exception as e:      # record, do not hide
                reviews.append({"reviewer": "gemini", "model": m, "verdict": "error", "issues": [str(e)[:300]], "unverified_claims": [], "usage": {}})
        blocks = [f for f in findings if f["severity"] == "block"]
        unver = list(dict.fromkeys(c for r in reviews for c in r["unverified_claims"]))
        ok = (not blocks) and all(r["verdict"] == "pass" for r in reviews) and not unver
        res = {"label": label, "rule_findings": findings, "reviews": reviews, "unverified_claims": unver,
               "single_vendor_gate": "pass" if ok else "not_passed", "note": "single vendor (Gemini x2): NOT the 2-independent-vendor standard"}
        (out / f"{label}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"== {label}: gate={res['single_vendor_gate']} unverified={len(unver)}")
        for r in reviews:
            print(f"  {r['model']}: verdict={r['verdict']} issues={len(r['issues'])} unverified={len(r['unverified_claims'])} usage={r.get('usage')}")
        print(json.dumps(res, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
