"""G-series video script generation + web-search fact verification (Anthropic API). Usage: script_gen.py BRIEF.json OUTDIR
Costs are computed from returned usage only (prices below are list prices; check the usage page for real billing)."""
import json, os, re, sys, time
import anthropic
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "studio"))
MODEL = os.environ.get("GEO3D_MODEL", "claude-sonnet-5-5")
CPS = 5.5  # ja chars/sec (measured with VOICEVOX in studio, 2026-11-22)
SCHEMA = {"type": "object", "properties": {
    "title_options": {"type": "array", "items": {"type": "string"}}, "hook": {"type": "string"},
    "sections": {"type": "array", "items": {"type": "object", "properties": {
        "heading": {"type": "string"}, "narration": {"type": "string"}, "visual_prompt": {"type": "string"}, "seconds": {"type": "integer"}},
        "required": ["heading", "narration", "visual_prompt", "seconds"], "additionalProperties": False}},
    "thumbnail_text": {"type": "string"}, "description": {"type": "string"}, "tags": {"type": "array", "items": {"type": "string"}},
    "fact_claims_to_verify": {"type": "array", "items": {"type": "string"}}, "ai_disclosure_needed": {"type": "boolean"}},
    "required": ["title_options", "hook", "sections", "thumbnail_text", "description", "tags", "fact_claims_to_verify", "ai_disclosure_needed"],
    "additionalProperties": False}
SYSTEM = """あなたは、AI支援の顔出しなし解説動画チャンネル(3D地形・地理)の脚本家です。ルール:
- 最初の10秒(冒頭1〜2文、約55字以内)は、最も印象的な具体的事実と、それが生む問いで始める。挨拶・チャンネル紹介・『今日は』は禁止。
- 事実に正確であること。日付・数値・固有名詞は実在し確認可能なもののみ。引用・統計・出典を創作しない。確実でない事は『とされる』『という説がある』と書き、断定しない。確認が必要な主張は全て fact_claims_to_verify に列挙する。
- 構成: 問い→(多くの人の理解)→データが示す事実(測量・公的機関・研究の種類を明示)→説が分かれる点→結論と確度→短いまとめ。省略した重要な要因を後で指摘されないよう、主な要因を網羅する。
- 自然な話し言葉。水増し禁止。実在の存命人物・他者の映像・著作物の引用はなし。
- visual_prompt は、自作の3D地形アニメーション(AWS Terrain Tilesの標高データ)で、どの範囲・カメラ・ラベルを見せるかを具体的に書く。
- narration の総文字数は target_narration_chars の±10%。各sectionの seconds は文字数÷chars_per_second。
- thumbnail_text は8〜14字。ai_disclosure_needed は音声・映像が合成なので true。説明欄に、AI利用と標高データの帰属表示を書く。"""
REVIEW = """あなたは事実確認者です。台本の事実主張を、ウェブ検索で一次資料・公的機関・信頼できる資料に当たって検証します。
JSONのみを返す: {"verdict":"pass|revise|block","issues":[{"claim":"","problem":"","correction":"","source":""}],"verified":[{"claim":"","source":""}],"unverified_claims":["..."]}
誤りは issues に正しい値と出典を書く。確認できなかったものは unverified_claims。誤りが1つでもあれば pass にしない。"""
PRICE = {"claude-sonnet-5-5": (3.0, 15.0), "claude-opus-5-5": (5.0, 25.0)}  # USD per 1M tokens, assumption; check billing
def usd(m, i, o): p = PRICE.get(m, (5.0, 25.0)); return (i * p[0] + o * p[1]) / 1e6
def _strip(o):
    if isinstance(o, dict): return {k: _strip(v) for k, v in o.items() if k != "additionalProperties"}
    if isinstance(o, list): return [_strip(x) for x in o]
    return o
def main_gemini(brief_path, out):
    from studio import gemini
    os.makedirs(out, exist_ok=True); b = json.load(open(brief_path)); model = os.environ.get("GEO3D_GEMINI_MODEL", "gemini-pro-latest"); log = {"provider": "gemini", "model": model}
    target = int(b["target_minutes"] * 60 * CPS)
    payload = {"brief": b, "target_narration_chars": target, "chars_per_second": CPS}
    body = {"systemInstruction": {"parts": [{"text": SYSTEM}]}, "contents": [{"parts": [{"text": json.dumps(payload, ensure_ascii=False)}]}],
            "generationConfig": {"responseMimeType": "application/json", "responseSchema": _strip(SCHEMA), "maxOutputTokens": 30000}}
    r = gemini.generate_content(model, body); u = gemini.usage(r); log["script"] = u
    script = json.loads(gemini.text_of(r)); script["_chars"] = sum(len(s["narration"]) for s in script["sections"]); script["_target_chars"] = target
    json.dump(script, open(os.path.join(out, "script.json"), "w"), ensure_ascii=False, indent=1)
    body = {"systemInstruction": {"parts": [{"text": REVIEW.replace("ウェブ検索", "Google検索")}]}, "contents": [{"parts": [{"text": json.dumps({"script": script}, ensure_ascii=False)}]}],
            "tools": [{"google_search": {}}]}
    r = gemini.generate_content(model, body); log["review"] = gemini.usage(r); text = gemini.text_of(r)
    m = re.search(r"\{.*\}", text, re.S)
    try: review = json.loads(m.group(0)) if m else {"verdict": "revise", "issues": ["no JSON"], "raw": text[:2000]}
    except Exception: review = {"verdict": "revise", "issues": ["bad JSON"], "raw": text[:2000]}
    json.dump(review, open(os.path.join(out, "review.json"), "w"), ensure_ascii=False, indent=1)
    log["note"] = "cost: token counts only; Gemini price table not held, USD unknown"
    json.dump(log, open(os.path.join(out, "cost.json"), "w"), indent=1); print(json.dumps(log))
def main_revise(src, out):
    from studio import gemini
    os.makedirs(out, exist_ok=True); model = os.environ.get("GEO3D_GEMINI_MODEL", "gemini-pro-latest")
    script = json.load(open(os.path.join(src, "script.json"))); review = json.load(open(os.path.join(src, "review.json"))); log = {"provider": "gemini", "model": model, "from": src}
    instr = "次の事実確認の指摘(issues)と未確認(unverified_claims)を全て反映して、台本全体を同じスキーマで書き直す。指摘された誤りは訂正値に直し、訂正に伴う前後の文脈も整合させる。確認できない数値は削るか『約』『とされる』で書く。総文字数は元と同程度を保つ。"
    body = {"systemInstruction": {"parts": [{"text": SYSTEM + "\n" + instr}]}, "contents": [{"parts": [{"text": json.dumps({"script": script, "review": review}, ensure_ascii=False)}]}],
            "generationConfig": {"responseMimeType": "application/json", "responseSchema": _strip(SCHEMA), "maxOutputTokens": 30000}}
    r = gemini.generate_content(model, body); log["revise"] = gemini.usage(r)
    new = json.loads(gemini.text_of(r)); new["_chars"] = sum(len(s["narration"]) for s in new["sections"]); new["_target_chars"] = script.get("_target_chars")
    json.dump(new, open(os.path.join(out, "script.json"), "w"), ensure_ascii=False, indent=1)
    body = {"systemInstruction": {"parts": [{"text": REVIEW.replace("ウェブ検索", "Google検索")}]}, "contents": [{"parts": [{"text": json.dumps({"script": new}, ensure_ascii=False)}]}], "tools": [{"google_search": {}}]}
    r = gemini.generate_content(model, body); log["review"] = gemini.usage(r); text = gemini.text_of(r); m = re.search(r"\{.*\}", text, re.S)
    try: rv = json.loads(m.group(0)) if m else {"verdict": "revise", "issues": ["no JSON"], "raw": text[:2000]}
    except Exception: rv = {"verdict": "revise", "issues": ["bad JSON"], "raw": text[:2000]}
    json.dump(rv, open(os.path.join(out, "review.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(log, open(os.path.join(out, "cost.json"), "w"), indent=1); print(json.dumps(log))
def main(brief_path, out):
    os.makedirs(out, exist_ok=True); b = json.load(open(brief_path)); c = anthropic.Anthropic(); total = 0.0; log = {}
    target = int(b["target_minutes"] * 60 * CPS)
    payload = {"brief": b, "target_narration_chars": target, "chars_per_second": CPS}
    r = c.beta.messages.create(model=MODEL, max_tokens=20000, betas=["server-side-fallback-2026-07-01"], fallbacks="default",
        thinking={"type": "adaptive"}, output_config={"effort": "medium", "format": {"type": "json_schema", "schema": SCHEMA}},
        system=SYSTEM, messages=[{"role": "user", "content": json.dumps(payload, ensure_ascii=False)}])
    u1 = usd(MODEL, r.usage.input_tokens, r.usage.output_tokens); total += u1
    log["script"] = {"model": getattr(r, "model", MODEL), "in": r.usage.input_tokens, "out": r.usage.output_tokens, "usd": round(u1, 4), "stop": r.stop_reason}
    script = json.loads(next(x.text for x in r.content if x.type == "text"))
    script["_chars"] = sum(len(s["narration"]) for s in script["sections"]); script["_target_chars"] = target
    json.dump(script, open(os.path.join(out, "script.json"), "w"), ensure_ascii=False, indent=1)
    msgs = [{"role": "user", "content": json.dumps({"script": script}, ensure_ascii=False)}]; tin = tout = ws = 0; resp = None
    for _ in range(5):
        resp = c.beta.messages.create(model=MODEL, max_tokens=12000, betas=["server-side-fallback-2026-07-01"], fallbacks="default",
            thinking={"type": "adaptive"}, output_config={"effort": "medium"},
            tools=[{"type": "web_search_20260209", "name": "web_search", "max_uses": 12}], system=REVIEW, messages=msgs)
        tin += resp.usage.input_tokens; tout += resp.usage.output_tokens
        st = getattr(resp.usage, "server_tool_use", None); ws += int(getattr(st, "web_search_requests", 0) or 0) if st else 0
        if resp.stop_reason != "pause_turn": break
        msgs = msgs + [{"role": "assistant", "content": resp.content}]
    u2 = usd(MODEL, tin, tout); total += u2
    log["review"] = {"in": tin, "out": tout, "web_searches": ws, "usd_tokens_only": round(u2, 4), "stop": resp.stop_reason}
    text = "".join(x.text for x in resp.content if x.type == "text")
    m = re.search(r"\{.*\}", text, re.S)
    try: review = json.loads(m.group(0)) if m else {"verdict": "revise", "issues": ["no JSON"], "raw": text[:2000]}
    except Exception: review = {"verdict": "revise", "issues": ["bad JSON"], "raw": text[:2000]}
    json.dump(review, open(os.path.join(out, "review.json"), "w"), ensure_ascii=False, indent=1)
    log["total_usd_tokens_only"] = round(total, 4); log["note"] = "web search is billed per search on top; not included"
    json.dump(log, open(os.path.join(out, "cost.json"), "w"), indent=1); print(json.dumps(log))
if __name__ == "__main__" and os.environ.get("GEO3D_REVISE_SRC"): main_revise(os.environ["GEO3D_REVISE_SRC"], sys.argv[2])
elif __name__ == "__main__": (main_gemini if os.environ.get("GEO3D_PROVIDER") == "gemini" else main)(sys.argv[1], sys.argv[2])
