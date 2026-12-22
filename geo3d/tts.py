"""Narration TTS with VOICEVOX (local engine in Actions). Writes per-section wav, timing.json (sentence-level) and srt.
Usage: tts.py SCRIPT.json OUTDIR   (env VOICEVOX_URL, VOICEVOX_SPEAKER)"""
import json, os, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "studio"))
from studio.voice import VoicevoxVoice, split_sentences, probe_duration
GAP, SEC_GAP, SR = float(os.environ.get("VOICEVOX_GAP", "0.25")), 0.6, 24000

def silence(path, sec):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-t", f"{sec}", "-c:a", "pcm_s16le", str(path)], check=True)

def srt_time(t):
    h, m, s = int(t // 3600), int(t % 3600 // 60), t % 60
    return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}"

def main(script_path, out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    script = json.load(open(script_path)); v = VoicevoxVoice()
    SPEED = float(os.environ.get("VOICEVOX_SPEED", "0.88"))   # first run at 1.0 gave 465 s (6.3 chars/s) < the 480 s floor of Q2 -> slower, calmer pace
    def one(sentence):
        q = v._post("/audio_query", params={"text": sentence, "speaker": v.speaker}).json(); q["speedScale"] = SPEED
        if os.environ.get("VOICEVOX_PAD"): q["prePhonemeLength"] = q["postPhonemeLength"] = float(os.environ["VOICEVOX_PAD"])   # sample 7 settings (0.05)
        return v._post("/synthesis", params={"speaker": v.speaker}, json=q).content
    v._one = one
    import requests
    sp = requests.get(v.base_url + "/speakers", timeout=30).json()
    name = next((f"{s['name']}({st['name']})" for s in sp for st in s["styles"] if st["id"] == v.speaker), "unknown")
    timing = {"speed_scale": SPEED, "speaker_id": v.speaker, "speaker": name, "sections": []}
    t = 0.0; srt = []; n = 0
    for si, sec in enumerate(script["sections"]):
        files, sents, st = [], [], t
        with tempfile.TemporaryDirectory() as td:
            for k, s in enumerate(split_sentences(sec["narration"])):
                f = Path(td) / f"{k:03d}.wav"; f.write_bytes(v._one(s)); d = probe_duration(f)
                g = Path(td) / f"{k:03d}g.wav"; silence(g, GAP)
                files += [f, g]; sents.append({"text": s, "start": round(t, 3), "end": round(t + d, 3)}); t += d + GAP
                n += 1; srt.append(f"{n}\n{srt_time(sents[-1]['start'])} --> {srt_time(sents[-1]['end'])}\n{s}\n")
            g = Path(td) / "secgap.wav"; silence(g, SEC_GAP); files.append(g); t += SEC_GAP
            lst = Path(td) / "l.txt"; lst.write_text("".join(f"file '{f}'\n" for f in files))
            wav = out / f"sec{si}.wav"
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-ac", "1", "-ar", str(SR), "-c:a", "pcm_s16le", str(wav)], check=True)
        timing["sections"].append({"index": si, "heading": sec["heading"], "start": round(st, 3), "duration": probe_duration(wav), "sentences": sents})
    timing["total_seconds"] = round(t, 3)
    json.dump(timing, open(out / "timing.json", "w"), ensure_ascii=False, indent=1)
    (out / "subs.srt").write_text("\n".join(srt), encoding="utf-8")
    print("speaker", name, "total", timing["total_seconds"], "sentences", n)

if __name__ == "__main__": main(sys.argv[1], sys.argv[2])
