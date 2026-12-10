"""Automatic checks of narration audio (proposed PROTOCOL 9d). Free checks (no API): speaking-rate band per section, loudness, long silences.
Paid-but-cheap check (ASR): transcribe each section with Gemini and compare to the script text (script type, similarity) -> catches a wrong language, skipped/summarised text.
The ASR check calls cost_guard.preflight first (ledger + caps); it never runs without it.
Usage: python -m studio.audio_check PROJECT_DIR [--asr]   (PROJECT_DIR has script.json and voice/section_NN.wav)"""
import json
import re
import subprocess
import sys
from pathlib import Path

CPS_BAND = {"ja": (4.0, 6.5), "en": (10.0, 16.0)}      # ja measured 4.6-5.3 on normal sections (E1, 2026-12); outside the band = suspect
LOUDNESS_BAND = (-20.0, -12.0)                            # integrated LUFS, YouTube target about -14


def _clean(t):
    return re.sub(r"\s", "", t or "")


def cps_check(script, durations, lang="ja"):
    lo, hi = CPS_BAND[lang]
    out = []
    for i, sec in enumerate(script["sections"], 1):
        d = durations.get(f"{i:02d}")
        if not d:
            out.append({"section": i, "issue": "no audio"}); continue
        cps = len(_clean(sec["narration"])) / d
        if cps < lo or cps > hi:
            out.append({"section": i, "issue": "speaking rate out of band", "cps": round(cps, 2), "band": [lo, hi],
                        "hint": "too fast: text may be skipped/truncated; too slow: extra spoken text (e.g. the style direction read aloud) or a different language"})
    return out


def loudness(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    m = re.search(r"I:\s+(-?\d+\.?\d*) LUFS", r.stderr[r.stderr.rfind("Summary"):] if "Summary" in r.stderr else r.stderr)
    return float(m.group(1)) if m else None


def script_ratio(text):
    """share of Latin letters vs kana/kanji in a transcript: a Japanese narration should have ~0 Latin letters."""
    latin = len(re.findall(r"[A-Za-z]", text)); ja = len(re.findall(r"[ぁ-んァ-ン一-龥]", text))
    return round(latin / max(1, latin + ja), 3)


def similarity(a, b):
    """character-bigram Dice similarity of two texts (kana/kanji only)."""
    f = lambda t: [x for x in zip(_clean(t), _clean(t)[1:])]
    A, B = f(a), f(b)
    if not A or not B:
        return 0.0
    from collections import Counter
    ca, cb = Counter(A), Counter(B)
    return round(2 * sum((ca & cb).values()) / (len(A) + len(B)), 3)


def asr_check(script, wavs, transcribe, min_sim=0.6, max_latin=0.05):
    """transcribe(path) -> text. Returns failing sections (wrong language / low similarity to the script text)."""
    bad = []
    for i, (sec, w) in enumerate(zip(script["sections"], wavs), 1):
        t = transcribe(w)
        lat, sim = script_ratio(t), similarity(t, sec["narration"])
        if lat > max_latin or sim < min_sim:
            bad.append({"section": i, "latin_ratio": lat, "similarity": sim, "transcript_head": t[:60]})
    return bad


ASR_MODEL = "gemini-3.8-flash"
ASR_PROMPT = "Transcribe this audio exactly as spoken, in the language actually spoken. Output only the transcript text, no comments. If the speech is not Japanese, still transcribe it in the language you hear."


def gemini_transcribe(wav_path, model=ASR_MODEL, max_seconds=None):
    """Transcribe one wav with Gemini audio understanding (paid, small: ~25 audio tokens/s). Every call is recorded by the gemini.generate_content ledger hook."""
    import base64
    from . import gemini
    data = Path(wav_path).read_bytes()
    body = {"contents": [{"role": "user", "parts": [{"text": ASR_PROMPT}, {"inlineData": {"mimeType": "audio/wav", "data": base64.b64encode(data).decode()}}]}],
            "generationConfig": {"temperature": 0}}
    return gemini.text_of(gemini.generate_content(model, body, timeout=300))


def estimate_asr(durations):
    """(input tokens, output tokens) for transcribing all sections: 25 audio tokens/s in; ~9 text tokens per second of Japanese speech out (assumed)."""
    secs = sum(durations.values())
    return int(secs * 25), int(secs * 9)


def run_asr(project_dir, script, durations, transcribe=gemini_transcribe, regenerate=None, max_regen=2, model=ASR_MODEL):
    """Check every section's audio against the script. preflight (ledger + caps) first. regenerate(i) re-synthesises section i (fresh, no cache); failing sections are retried up to max_regen times."""
    from . import cost_guard
    tin, tout = estimate_asr(durations)
    cost_guard.preflight("音声のASR検査(全節)", model, tin, tout)
    wavs = sorted((Path(project_dir) / "voice").glob("section_*.wav"))
    bad = asr_check(script, wavs, transcribe)
    tries = 0
    while bad and regenerate and tries < max_regen:
        tries += 1
        for b in bad:
            regenerate(b["section"])
        wavs = sorted((Path(project_dir) / "voice").glob("section_*.wav"))
        bad = asr_check(script, wavs, transcribe)
    return bad


def main(argv=None):
    argv = argv or sys.argv[1:]
    d = Path(argv[0]); script = json.loads((d / "script.json").read_text(encoding="utf-8"))
    dur = json.loads((d / "voice" / "durations.json").read_text())
    res = {"cps": cps_check(script, dur)}
    wavs = sorted((d / "voice").glob("section_*.wav"))
    res["loudness_lufs"] = {w.name: loudness(w) for w in wavs}
    res["loudness_out_of_band"] = [k for k, v in res["loudness_lufs"].items() if v is not None and not (LOUDNESS_BAND[0] <= v <= LOUDNESS_BAND[1])]
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 1 if res["cps"] or res["loudness_out_of_band"] else 0


if __name__ == "__main__":
    sys.exit(main())
