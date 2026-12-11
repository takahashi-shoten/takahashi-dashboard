"""Two-vendor fact-check loop: Gemini+search and Claude+search must BOTH pass; otherwise revise (Gemini writes) with the merged issues.
Usage: two_vendor_loop.py SRC_SCRIPT.json OUT_DIR [max_rounds]"""
import json, os, re, sys, tempfile
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "studio"))
from script_gen import SYSTEM, SCHEMA, REVIEW, _strip
import claude_review
from studio import gemini
GM = os.environ.get("GEO3D_GEMINI_MODEL", "gemini-pro-latest")
def parse(text):
    m = re.search(r"\{.*\}", text, re.S)
    try: return json.loads(m.group(0)) if m else {"verdict": "revise", "issues": ["no JSON"], "raw": text[:2000]}
    except Exception: return {"verdict": "revise", "issues": ["bad JSON"], "raw": text[:2000]}
def gemini_review(script):
    body = {"systemInstruction": {"parts": [{"text": REVIEW.replace("ウェブ検索", "Google検索")}]}, "contents": [{"parts": [{"text": json.dumps({"script": script}, ensure_ascii=False)}]}], "tools": [{"google_search": {}}]}
    r = gemini.generate_content(GM, body); rv = parse(gemini.text_of(r)); rv["_usage"] = gemini.usage(r); return rv
def claude_rev(script):
    with tempfile.TemporaryDirectory() as td:
        sp, op = os.path.join(td, "s.json"), os.path.join(td, "o.json"); json.dump(script, open(sp, "w"), ensure_ascii=False); claude_review.main(sp, op); return json.load(open(op))
def revise(script, issues):
    instr = "次の事実確認の指摘と未確認事項を全て反映して台本全体を同じスキーマで書き直す。根拠が確認できない主張・断定が強すぎる表現は削除するか、『〜とされる』『〜という説もある』に弱める。訂正値は指摘の correction に従う。文字数は元と同程度(±10%)を保ち、削った分は確認済みの事実の説明で補う。冒頭のhookは変えない。"
    tgt = script.get("_target_chars") or 0
    if tgt and script.get("_chars", 0) < 0.9 * tgt:
        instr += f" 【文字数不足】現在{script['_chars']}字。目標{tgt}字(±10%)まで必ず増やす。増やす内容は、確認できる事実に基づく仕組みの説明・具体例・対策(公的機関の取り組み、個人ができる確認方法)に限り、新しい数値や出典を創作しない。"
    body = {"systemInstruction": {"parts": [{"text": SYSTEM + "\n" + instr}]}, "contents": [{"parts": [{"text": json.dumps({"script": script, "issues": issues}, ensure_ascii=False)}]}],
            "generationConfig": {"responseMimeType": "application/json", "responseSchema": _strip(SCHEMA), "maxOutputTokens": 30000}}
    r = gemini.generate_content(GM, body); new = json.loads(gemini.text_of(r)); new["_chars"] = sum(len(s["narration"]) for s in new["sections"]); new["_target_chars"] = script.get("_target_chars"); return new, gemini.usage(r)
def main(src, out, rounds=3):
    os.makedirs(out, exist_ok=True); script = json.load(open(src)); log = []
    for i in range(rounds + 1):
        g, c = gemini_review(script), claude_rev(script)
        d = os.path.join(out, f"round{i}"); os.makedirs(d, exist_ok=True)
        json.dump(script, open(os.path.join(d, "script.json"), "w"), ensure_ascii=False, indent=1); json.dump({"gemini": g, "claude": c}, open(os.path.join(d, "reviews.json"), "w"), ensure_ascii=False, indent=1)
        ok = g.get("verdict") == "pass" and c.get("verdict") == "pass" and not g.get("unverified_claims") and not c.get("issues")
        log.append({"round": i, "gemini": g.get("verdict"), "claude": c.get("verdict"), "g_issues": len(g.get("issues", [])), "c_issues": len(c.get("issues", [])), "c_unverified": len(c.get("unverified_claims", [])), "chars": script["_chars"], "both_pass": ok})
        print(log[-1], flush=True)
        if ok or i == rounds: break
        issues = {"gemini_issues": g.get("issues", []), "claude_issues": c.get("issues", []), "unverified": g.get("unverified_claims", []) + c.get("unverified_claims", [])}
        script, u = revise(script, issues); log[-1]["revise_usage"] = u
    json.dump(log, open(os.path.join(out, "loop_log.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(script, open(os.path.join(out, "final_script.json"), "w"), ensure_ascii=False, indent=1)
    json.dump({"gemini": g, "claude": c, "both_pass": log[-1]["both_pass"]}, open(os.path.join(out, "final_review.json"), "w"), ensure_ascii=False, indent=1)
if __name__ == "__main__": main(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 3)
