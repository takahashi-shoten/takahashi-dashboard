"""Minimal Gemini REST client (raw HTTP, `requests`). generateContent only. Never logs or echoes the key."""
import base64
import os

import requests

from .errors import NotConnected

BASE = "https://generativelanguage.googleapis.com/v1beta/models/"


class GeminiError(RuntimeError):
    pass


def api_key() -> str:
    k = os.environ.get("GEMINI_API_KEY", "").strip()
    if not k:
        raise NotConnected("set GEMINI_API_KEY (Google AI Studio key)")
    return k


def _ledger_on():
    return os.environ.get("COST_LEDGER_OFF") != "1" and os.environ.get("GITHUB_ACTIONS") == "true" or os.environ.get("COST_LEDGER")


def generate_content(model, body, session=None, timeout=180):
    if _ledger_on():                                   # PROTOCOL 9c: refuse a call when the daily/monthly cap is already exceeded
        from . import cost_guard
        cost_guard.check(0)
    r = (session or requests).post(f"{BASE}{model}:generateContent", json=body, timeout=timeout,
                                   headers={"x-goog-api-key": api_key(), "Content-Type": "application/json"})
    if r.status_code != 200:
        try:
            msg = r.json().get("error", {}).get("message", "")
        except ValueError:
            msg = ""
        raise GeminiError(f"HTTP {r.status_code}: {msg[:1200]}")
    resp = r.json()
    if _ledger_on():                                   # one ledger row per call (tokens measured)
        try:
            from . import cost_guard
            m = resp.get("usageMetadata", {}) or {}
            n_img = sum(1 for c in (resp.get("candidates") or []) for p in ((c.get("content") or {}).get("parts") or []) if p.get("inlineData") or p.get("inline_data")) if "image" in model else 0
            cost_guard.record_call("gemini", model, int(m.get("promptTokenCount", 0)), int(m.get("candidatesTokenCount", 0)) + int(m.get("thoughtsTokenCount", 0)), images=n_img)
        except Exception as e:                          # never hide a ledger failure
            import sys
            print(f"[cost ledger] WARNING: could not record call: {e}", file=sys.stderr)
    return resp


def usage(resp) -> dict:
    m = resp.get("usageMetadata", {}) or {}
    return {"input_tokens": int(m.get("promptTokenCount", 0)), "output_tokens": int(m.get("candidatesTokenCount", 0)),
            "thought_tokens": int(m.get("thoughtsTokenCount", 0))}


def _parts(resp):
    cands = resp.get("candidates") or []
    return ((cands[0].get("content") or {}).get("parts") or []) if cands else []


def text_of(resp) -> str:
    return "".join(p.get("text", "") for p in _parts(resp) if "text" in p and not p.get("thought"))


def first_image(resp):
    """(mime_type, bytes) of the first inline image, or None."""
    for p in _parts(resp):
        d = p.get("inlineData") or p.get("inline_data")
        if d and d.get("data"):
            return d.get("mimeType") or d.get("mime_type") or "image/png", base64.b64decode(d["data"])
    return None


def tts(model, text, voice, style="", session=None, timeout=180):
    """Gemini text-to-speech. Returns (pcm16_mono_bytes, sample_rate, usage). `style` is a natural-language direction (English works best)."""
    prompt = f"{style}\n\n{text}" if style else text
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    resp = generate_content(model, body, session, timeout)
    for p in _parts(resp):
        d = p.get("inlineData") or p.get("inline_data")
        if d and d.get("data"):
            mime = d.get("mimeType") or d.get("mime_type") or ""
            rate = 24000
            if "rate=" in mime:
                rate = int(mime.split("rate=")[1].split(";")[0])
            return base64.b64decode(d["data"]), rate, usage(resp)
    raise GeminiError("response contained no audio")
