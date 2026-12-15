"""個別レポートの『総合解説』をGeminiで生成し、自動点検する(Actions上で実行。入力はテスト用の架空の生年月日のみ)。Usage: python -m studio.fortune_personal OUTDIR"""
import json, re, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from fortune_engine.personal import profile, facts_for
from fortune_engine.engine import ZODIAC
from . import gemini
from .fortune_costs import log_call
MODEL = "gemini-3.8-flash"
CASES = [("あおい", (1999, 4, 2), "恋愛"), ("みなと", (1991, 7, 5), "仕事"), ("ことは", (1983, 3, 8), "お金")]
FORBID = ["必ず", "絶対", "確実", "100%", "的中", "当たります", "運命が決まる", "不幸", "災い", "危険", "大凶", "保証します", "間違いなく", "http", "@"]
PROMPT = """あなたは占星術の伝統的な読み方にもとづく読み物を書く、AIのライターです。次の『計算済みの事実』だけを使い、{nick}さんへの総合解説を日本語で450〜600字で書いてください。
規則: ①事実にない星座名・日付・数字は書かない(領域の番号は事実の数字をそのまま使う) ②『とされます』『と読まれます』など、伝統的な読みであることが分かる言い方にする ③当たる・必ず・運命・保証・断定をしない ④不安を煽らない。温かく励ます語り口 ⑤関心テーマ『{interest}』に重点を置く ⑥『AIが作成した』とは本文に書かない(別の箇所で明示済み)。⑦『月星座』が『確定しない』場合は、月星座を断定せず、確定していないことに一言触れるか、月星座には触れない。
JSONのみで出力: {{"narrative":"本文"}}
事実: {facts}"""
def lint(text, facts):
    errs = [f"禁止語:{w}" for w in FORBID if w in text]
    allowed = {facts[k] for k in ("太陽星座", "水星", "金星", "火星")} | set(facts.get("月星座候補", [])) | ({facts["月星座"]} if "月星座候補" not in facts else set())
    for s in ZODIAC:
        if s in text and s not in allowed: errs.append(f"事実にない星座:{s}")
    allowed_num = {str(v) for k, v in facts.items() if isinstance(v, int)} | {"2027", "1"} | set(re.findall(r"\d+", facts["木星の移動日"]))
    for n in re.findall(r"\d+", text):
        if n not in allowed_num: errs.append(f"事実にない数字:{n}")
    if not 350 <= len(text) <= 800: errs.append(f"長さ{len(text)}")
    return errs
def main(outdir):
    out = Path(outdir); out.mkdir(parents=True, exist_ok=True); res = []; tin = tout = tth = 0
    for nick, (y, m, d), interest in CASES:
        prof = profile(y, m, d); facts = facts_for(prof, interest); t0 = time.time(); attempts = []
        for attempt in range(2):
            body = {"contents": [{"role": "user", "parts": [{"text": PROMPT.format(nick=nick, interest=interest, facts=json.dumps(facts, ensure_ascii=False))}]}],
                    "generationConfig": {"temperature": 0.7, "responseMimeType": "application/json"}}
            r = gemini.generate_content(MODEL, body); u = gemini.usage(r); log_call(str(out / "api_calls.csv"), MODEL, u, "fortune_personal"); tin += u["input_tokens"]; tout += u["output_tokens"]; tth += u["thought_tokens"]
            mt = re.search(r"\{.*\}", gemini.text_of(r), re.S); text = json.loads(mt.group(0)).get("narrative", "") if mt else ""
            errs = lint(text, facts); attempts.append({"errors": errs, "chars": len(text)})
            if not errs: break
        res.append({"nick": nick, "birth": f"{y}-{m:02d}-{d:02d}", "interest": interest, "profile": prof, "facts": facts, "narrative": text, "lint_errors": errs, "attempts": attempts, "seconds": round(time.time() - t0, 1)})
    (out / "personal_narratives.json").write_text(json.dumps({"cases": res, "tokens": {"in": tin, "out": tout, "thought": tth}}, ensure_ascii=False, indent=1)); print(json.dumps({"tokens": [tin, tout, tth], "lint": [c["lint_errors"] for c in res]}, ensure_ascii=False))
if __name__ == "__main__": main(sys.argv[1])
