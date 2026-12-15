"""Produce a video from an EXISTING script.json using Gemini only (no Anthropic key): storyboard (Gemini text) -> voice (Gemini TTS) -> images
(Gemini image, hybrid) -> edit -> preview/thumbnail. Used when the Claude API is unavailable (credit/ outage). QA is NOT done here (see qa_gemini.py).
Usage: python -m studio.produce_gemini SCRIPT_JSON OUTDIR [lang] [style]"""
import json
import os
import re
import shutil
import sys
from pathlib import Path

from . import brief, edit, gemini, ledger, storyboard, visuals, voice

TEXT_MODEL = os.environ.get("STUDIO_STORYBOARD_MODEL_GEMINI", "gemini-pro-latest")


def _gemini_call(con, client, project_id, model, payload):
    sysmsg = storyboard.SYSTEM + "\n\nReturn ONLY a JSON object (no markdown fences) that matches this JSON schema:\n" + json.dumps(storyboard.SCHEMA)
    body = {"systemInstruction": {"parts": [{"text": sysmsg}]},
            "contents": [{"role": "user", "parts": [{"text": json.dumps(payload, ensure_ascii=False)}]}],
            "generationConfig": {"responseMimeType": "application/json", "maxOutputTokens": 60000, "temperature": 0.6}}
    resp = gemini.generate_content(TEXT_MODEL, body, timeout=600)
    u = gemini.usage(resp)
    ledger.record_usage(con, project_id, "storyboard", "gemini", TEXT_MODEL, u["input_tokens"], u["output_tokens"] + u["thought_tokens"])
    txt = gemini.text_of(resp).strip()
    txt = re.sub(r"^```(?:json)?\s*|\s*```$", "", txt)
    return json.loads(txt)


def main(argv=None):
    argv = argv or sys.argv[1:]
    src, out = Path(argv[0]), Path(argv[1])
    lang = argv[2] if len(argv) > 2 else "ja"
    style = argv[3] if len(argv) > 3 else "history"
    os.environ["STUDIO_VISUAL_STYLE"] = style
    out.mkdir(parents=True, exist_ok=True)
    shutil.copy(src, out / "script.json")
    data = json.loads((out / "script.json").read_text(encoding="utf-8"))
    con = ledger.connect(":memory:")
    pid = brief.create_project(con, {"genre": "history", "lang": lang, "platform": "youtube"}, title=data["title_options"][0])
    storyboard._call = _gemini_call            # route the storyboard LLM call to Gemini (same prompt/schema, same validation)
    reuse = os.environ.get("REUSE_STORYBOARD")  # path of an existing storyboard.json (same script beats/prompts): no storyboard LLM call, 0 cost
    if reuse and Path(reuse).exists():
        shutil.copy(reuse, out / "storyboard.json")
        sb = json.loads((out / "storyboard.json").read_text(encoding="utf-8"))
    else:
        sb = storyboard.make_storyboard(con, None, pid, out, lang)
    print("storyboard beats:", len(sb["beats"]), flush=True)
    vp = voice.GeminiVoice(voice="Iapetus")
    durations = voice.render_voice(out, vp, lang)
    for u in getattr(vp, "usage", []):
        ledger.record_usage(con, pid, "voice", "gemini", getattr(vp, "model", "tts"), u["input_tokens"], u["output_tokens"])
    print("narration seconds:", round(sum(durations.values()), 1), flush=True)
    if os.environ.get("VOICE_ASR_CHECK") == "1":            # PROTOCOL 9d: language / skipped-text check of every section (paid, small; preflight inside)
        from . import audio_check

        def regen(i):
            key = f"{i:02d}"
            sec = data["sections"][i - 1]
            cp = vp._cache_path(vp.model, sec["narration"], vp._style(lang))
            cp.unlink(missing_ok=True)
            durations[key] = vp.synthesize(sec["narration"], lang, out / "voice" / f"section_{key}.wav")
        bad = audio_check.run_asr(out, data, durations, regenerate=regen)
        (out / "audio_check.json").write_text(json.dumps({"failing_sections": bad}, ensure_ascii=False, indent=1), encoding="utf-8")
        print("audio check failing sections:", [b["section"] for b in bad], flush=True)
        if bad:
            raise SystemExit("audio check failed for sections %s: not producing the video" % [b["section"] for b in bad])
    if os.environ.get("COST_LEDGER") or os.environ.get("GITHUB_ACTIONS") == "true":     # PROTOCOL 9c: estimate before the expensive step; >200 JPY is written to the ledger first, caps enforced
        from . import cost_guard
        proj = cost_guard.preflight("画像生成 %s 枚(%s)" % (len(sb["beats"]), src.name), "gemini-3.1-flash-image", 0, 0, images=len(sb["beats"]))
        print("estimated image cost (upper bound, JPY):", round(proj), flush=True)
    ip = visuals.HybridImage(style=style, max_share=0.3)
    paths = storyboard.render_beats(out, ip)
    print("images:", len(paths), flush=True)
    from . import produce as _produce
    tok, usd = _produce.image_cost(ip)
    ledger.record_usage(con, pid, "images", "gemini", getattr(ip, "model", "?"), 0, tok, usd)
    cut = float(os.environ.get("CUT_SECONDS", "0") or 0)      # >0: split each image into sub-cuts with different framings (free, ffmpeg)
    peak_cut = float(os.environ.get("PEAK_CUT_SECONDS", "0") or 0)   # faster cuts in the climax window (0.78-0.90 of the length)
    edit.assemble(out, cut_seconds=cut or None, peak_cut_seconds=peak_cut or None)
    bgm_file, bgm_proc = os.environ.get("BGM_FILE"), os.environ.get("BGM_PROCEDURAL")
    if bgm_file or bgm_proc:                                  # BGM under the narration, building up before the climax (2026-12-10 pacing study). BGM_FILE = a track whose licence was checked; BGM_PROCEDURAL = free generated bed
        from . import music
        shutil.copy(out / "final.mp4", out / "final_narration.mp4")
        if not bgm_file:
            bgm_file = str(music.ProceduralBed(bgm_proc if bgm_proc not in ("1", "true") else "calm").render(music.probe_duration(out / "final.mp4"), out / "bgm_bed.wav"))
        music.mix_bgm(out / "final_narration.mp4", bgm_file, out / "final.mp4", bgm_db=float(os.environ.get("BGM_DB", "-26")),
                      rise_db=float(os.environ.get("BGM_RISE_DB", "6")))
    edit.make_thumbnail(out, data["title_options"][0], data.get("thumbnail_text"))
    edit.make_preview(out)
    rows = [dict(r) for r in con.execute("SELECT stage, provider, model, input_tokens, output_tokens, usd FROM costs WHERE project_id=?", (pid,))]
    rep = {"script": str(src), "style": style, "narration_seconds": round(sum(durations.values()), 1), "images": len(paths),
           "costs": rows, "qa": "NOT RUN here (Gemini x2 insensitive: see QA_GEMINI result); Claude QA pending credit"}
    (out / "report.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(rep, ensure_ascii=False)[:2000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
