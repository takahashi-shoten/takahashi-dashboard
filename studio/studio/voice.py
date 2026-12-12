"""Voice stage: narration wav per section, durations measured with ffprobe."""
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path
from typing import Protocol

from .errors import NotConnected

CHARS_PER_SEC = {"ja": 5.5, "en": 15.0}   # ja measured with real VOICEVOX 2026-11-22
SAMPLE_RATE = 24000


def _run(cmd):
    return subprocess.run(cmd, check=True, capture_output=True, text=True).stdout


def probe_duration(path: Path) -> float:
    out = _run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)])
    return round(float(out.strip()), 3)


class VoiceProvider(Protocol):
    def synthesize(self, text: str, lang: str, out_path: Path) -> float: ...
    def describe(self) -> dict: ...


class MockVoice:
    """Silent track, length proportional to text length. Never a real voice."""

    def synthesize(self, text, lang, out_path):
        secs = max(0.5, len(text) / CHARS_PER_SEC.get(lang, CHARS_PER_SEC["en"]))
        Path(out_path).parent.mkdir(parents=True, exist_ok=True)
        _run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"anullsrc=r={SAMPLE_RATE}:cl=mono",
              "-t", f"{secs:.3f}", "-c:a", "pcm_s16le", str(out_path)])
        return probe_duration(out_path)

    def describe(self):
        return dict(stage="voice", status="mock", note="MockVoice: silent audio, length from text size; not real narration")


def split_sentences(text: str) -> list[str]:
    parts = re.findall(r"[^。！？!?\n]+[。！？!?]?", text)
    return [p.strip() for p in parts if p.strip()]


class VoicevoxVoice:
    """Local VOICEVOX engine (HTTP). Unit-tested with a fake session only; not verified against a real engine."""

    def __init__(self, base_url=None, speaker=None, session=None, timeout=60):
        self.base_url = (base_url or os.environ.get("VOICEVOX_URL", "http://127.0.0.1:50021")).rstrip("/")
        self.speaker = int(speaker if speaker is not None else os.environ.get("VOICEVOX_SPEAKER", 3))
        self.timeout = timeout
        if session is None:
            import requests
            session = requests.Session()
        self.session = session

    def _post(self, path, **kw):
        import requests
        try:
            r = self.session.post(self.base_url + path, timeout=self.timeout, **kw)
            r.raise_for_status()
        except (requests.ConnectionError, requests.Timeout) as e:
            raise NotConnected(f"VOICEVOX engine unreachable at {self.base_url} "
                               f"(start the engine or set VOICEVOX_URL; speaker via VOICEVOX_SPEAKER): {type(e).__name__}") from e
        return r

    def _one(self, sentence):
        q = self._post("/audio_query", params={"text": sentence, "speaker": self.speaker})
        return self._post("/synthesis", params={"speaker": self.speaker}, json=q.json()).content

    def synthesize(self, text, lang, out_path):
        sentences = split_sentences(text) or [text]
        out_path = Path(out_path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory() as td:
            files = []
            for i, sent in enumerate(sentences):
                f = Path(td) / f"s{i:03d}.wav"
                f.write_bytes(self._one(sent))
                files.append(f)
            lst = Path(td) / "list.txt"
            lst.write_text("".join(f"file '{f}'\n" for f in files))
            _run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                  "-ac", "1", "-ar", str(SAMPLE_RATE), "-c:a", "pcm_s16le", str(out_path)])
        return probe_duration(out_path)

    def describe(self):
        return dict(stage="voice", status="not_connected",
                    note=f"VoicevoxVoice: needs a running VOICEVOX engine at {self.base_url}; not verified against a real engine")


class EnglishVoice:
    """TODO: English TTS. The provider (OpenAI / ElevenLabs) API must be written from its current docs and verified with a real key."""

    def synthesize(self, text, lang, out_path):
        raise NotConnected("set OPENAI_API_KEY or ELEVENLABS_API_KEY and implement EnglishVoice from the provider's current docs")

    def describe(self):
        return dict(stage="voice", status="not_connected", note="EnglishVoice: stub, set OPENAI_API_KEY or ELEVENLABS_API_KEY")


class GeminiVoice:
    """Gemini text-to-speech (prebuilt voice + style direction). Chosen by the owner after listening (Iapetus, Alnilam, Charon).
    Voices can drift a little between calls; every call gets the identical direction."""
    name = "GeminiVoice"
    short_chars_per_sec = {"ja": 4.8, "en": 12.5}    # planning rate for Shorts (short chunks read slower than long passages)
    chars_per_sec = {"ja": 5.5, "en": 12.5}      # ja: "warm" direction measured 5.4-5.7; en: plain/short direction measured 12.7-13.5 chars/s on an 89-char sample, 12.5 is conservative
    STYLE = {"ja": ("Read the following Japanese text as a middle-aged Japanese male narrator talking to a friend. "
                    "Natural spoken Japanese, no announcer tone, no theatrical acting. "
                    "Warm and friendly, a faint smile in the voice, relaxed conversational pace, like talking over coffee."),
             # English: a LONG direction made Gemini TTS read ~2.5x too slowly (measured 2026-11-22: 5.4 vs 13.5 chars/s), so none for long-form
             "en": ""}
    STYLE_SHORT = {"en": "Say quickly and energetically:",      # short direction measured at 12.7 chars/s
                   "ja": ""}            # plain: measured 4.7-5.7 chars/s on short Japanese chunks; directions made it unstable (3.1-6.0)

    def __init__(self, voice="Iapetus", model=None, style=None, session=None, retries=5, sleep=None):
        import os
        import time
        self.voice = voice
        self.model = model or os.environ.get("STUDIO_GEMINI_TTS_MODEL", "gemini-3.8-flash-tts")
        self.style, self.session, self.retries = style, session, retries
        self.sleep = sleep or time.sleep
        self.usage = []
        self.min_interval = 0 if sleep else 6

    # Per-model daily request limit (100/day on Tier 1, measured 2026-11-23). On a daily-limit 429 retrying the same model is pointless,
    # so fall back to the next model (each has its own daily quota). A different model may sound slightly different: `models_used` records it.
    FALLBACK_MODELS = ["gemini-3.8-flash-lite-tts", "gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts"]

    def _cache_path(self, model, text, style):
        import hashlib
        import os
        key = hashlib.sha256("\x00".join([model, self.voice, style or "", text]).encode()).hexdigest()[:32]
        d = Path(os.environ.get("STUDIO_TTS_CACHE", Path(__file__).resolve().parent.parent / "work" / "tts_cache"))
        return d / f"{key}.pcm"

    STYLE_JA_OPTIONS = {"none": "", "jp": "落ち着いた中年の日本人男性のナレーターとして、友人に話しかけるように、自然な話し言葉の日本語で、穏やかに読み上げてください。"}

    def _style(self, lang):
        import os
        if self.style is not None:
            return self.style
        opt = os.environ.get("VOICE_STYLE_JA")              # diagnosis/fix of an English-start defect (E1 v4, 2026-12-10): 'none' = no direction, 'jp' = Japanese direction
        if lang == "ja" and opt in self.STYLE_JA_OPTIONS:
            return self.STYLE_JA_OPTIONS[opt]
        return self.STYLE.get(lang, self.STYLE["en"])

    @staticmethod
    def chunk_text(text, max_chars):
        """Split at sentence ends into chunks <= max_chars (a longer single sentence stays whole). max_chars falsy = no split."""
        if not max_chars or len(text) <= max_chars:
            return [text]
        out, cur = [], ""
        for sent in split_sentences(text):
            if cur and len(cur) + len(sent) > max_chars:
                out.append(cur); cur = ""
            cur += sent
        if cur:
            out.append(cur)
        return out

    def synthesize(self, text, lang, out_path):
        import os
        import wave
        mc = getattr(self, "max_chars", None)
        if mc is None:
            mc = int(os.environ.get("VOICE_MAX_CHARS", "0") or 0)
        pcms, rate = [], 24000
        for chunk in self.chunk_text(text, mc):
            pcm, rate = self._synth_pcm(chunk, lang)
            pcms.append(pcm)
        Path(out_path).parent.mkdir(parents=True, exist_ok=True)
        data = b"".join(pcms)
        with wave.open(str(out_path), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(data)
        return len(data) / 2 / rate

    def _synth_pcm(self, text, lang):
        from . import gemini
        style = self._style(lang)
        models = [self.model] + [m for m in self.FALLBACK_MODELS if m != self.model]
        self.models_used = getattr(self, "models_used", [])
        last = None
        pcm = rate = u = None
        for model in models:
            cp = self._cache_path(model, text, style)
            if cp.exists():                       # identical request already paid for: reuse (no API call)
                pcm, rate, u = cp.read_bytes(), 24000, {"cached": True}
                self.models_used.append(model + " (cache)")
                break
            self.sleep(self.min_interval)         # pace calls
            daily = False
            for attempt in range(self.retries + 1):
                try:
                    pcm, rate, u = gemini.tts(model, text, self.voice, style, self.session)
                    break
                except gemini.GeminiError as e:
                    last = e
                    msg = str(e)
                    if "per_day" in msg or "requests per day" in msg:
                        daily = True
                        break                     # this model's daily quota is gone: try the next model
                    if not any(c in msg for c in ("HTTP 429", "HTTP 500", "HTTP 502", "HTTP 503", "HTTP 504", "no audio")) or attempt == self.retries:
                        raise
                    self.sleep(min(65, 2 ** attempt * 8))
            if pcm is not None:
                cp.parent.mkdir(parents=True, exist_ok=True)
                cp.write_bytes(pcm)
                self.models_used.append(model)
                break
            if not daily:
                raise last
        if pcm is None:
            raise last
        self.usage.append(u)
        return pcm, rate

    def describe(self):
        import os
        ok = bool(os.environ.get("GEMINI_API_KEY"))
        return dict(stage="voice", status="done" if ok else "not_connected", note=f"GeminiVoice {self.model} voice={self.voice}")


def render_voice(project_dir: Path, provider: VoiceProvider, lang: str) -> dict:
    project_dir = Path(project_dir)
    script = json.loads((project_dir / "script.json").read_text(encoding="utf-8"))
    out = project_dir / "voice"
    out.mkdir(parents=True, exist_ok=True)
    durations = {}
    for i, sec in enumerate(script["sections"], 1):
        key = f"{i:02d}"
        durations[key] = provider.synthesize(sec["narration"], lang, out / f"section_{key}.wav")
    (out / "durations.json").write_text(json.dumps(durations, indent=1))
    return durations


def describe(provider: VoiceProvider) -> dict:
    return provider.describe()


def fit_to_total(project_dir: Path, durations: dict, max_total: float, pause: float = 0.2, max_factor: float = 1.3) -> dict:
    """Safety net for Shorts: if narration + pauses exceed `max_total`, speed every section up with ffmpeg `atempo` (pitch preserved).
    Raises ValueError when more than `max_factor` would be needed (the script, not the audio, must then be shortened)."""
    project_dir = Path(project_dir)
    total = sum(durations.values()) + pause * len(durations)
    if total <= max_total:
        return durations
    factor = (sum(durations.values())) / (max_total - pause * len(durations) - 0.05)
    if factor > max_factor:
        raise ValueError(f"narration {sum(durations.values()):.1f}s needs x{factor:.2f} speed-up to fit {max_total}s; shorten the script")
    out = {}
    for key, d in durations.items():
        f = project_dir / "voice" / f"section_{key}.wav"
        tmp = f.with_suffix(".fast.wav")
        _run(["ffmpeg", "-y", "-v", "error", "-i", str(f), "-filter:a", f"atempo={factor:.4f}", str(tmp)])
        tmp.replace(f)
        out[key] = probe_duration(f)
    (project_dir / "voice" / "durations.json").write_text(json.dumps(out, indent=1))
    return out
