"""Write a history script with Gemini (Google Search grounding) when the Claude API is unavailable. Reuses script.py's system prompt, history guide,
schema, length control and normalisation; only the model call is swapped. Usage: python -m studio.script_gemini OUT_JSON "TOPIC / ANGLE" [target_seconds]"""
import json
import re
import sys
from pathlib import Path

from . import brief as _brief, gemini, ledger, script

TEXT_MODEL = "gemini-pro-latest"


def _call(con, client, project_id, stage, system, payload):
    sysmsg = (system + "\n\nUse Google Search to check dates, names and what the primary sources say before writing. "
              "Return ONLY one JSON object (no markdown fences, no commentary) that matches this JSON schema:\n" + json.dumps(script.SCHEMA))
    body = {"systemInstruction": {"parts": [{"text": sysmsg}]},
            "contents": [{"role": "user", "parts": [{"text": json.dumps(payload, ensure_ascii=False)}]}],
            "tools": [{"google_search": {}}],
            "generationConfig": {"maxOutputTokens": 60000, "temperature": 0.7}}
    resp = gemini.generate_content(TEXT_MODEL, body, timeout=900)
    u = gemini.usage(resp)
    ledger.record_usage(con, project_id, stage, "gemini", TEXT_MODEL, u["input_tokens"], u["output_tokens"] + u["thought_tokens"])
    txt = gemini.text_of(resp).strip()
    m = re.search(r"\{.*\}", txt, re.S)
    if not m:
        raise RuntimeError("Gemini script reply had no JSON object")
    return json.loads(m.group(0)), 0.0


def main(argv=None):
    argv = argv or sys.argv[1:]
    out, topic = Path(argv[0]), argv[1]
    target = int(argv[2]) if len(argv) > 2 else 1150
    con = ledger.connect(":memory:")
    b = {"genre": "history", "lang": "ja", "platform": "youtube", "topic": topic, "audience": "日本語話者の歴史・戦国好きの成人"}
    pid = _brief.create_project(con, b)
    script._call = _call
    data = script.write_script(con, None, pid, target_seconds=target, chars_per_sec=5.5)
    if data is None:
        raise SystemExit("script refused")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print("chars:", script.narration_chars(data), "sections:", len(data["sections"]), "title:", data["title_options"][0])
    print("claims_to_verify:", len(data["fact_claims_to_verify"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
