"""Blind listening samples for narration research. Usage: voice_samples.py OUTDIR   (env VOICEVOX_URL, GEMINI_API_KEY)
Same ~35 s text (end of section 4 + section 5 of G1 v2 rev3) in several voices; objective metrics; shuffled order with answer key; one mp4 (number card + announcer + sample) for phones."""
import base64, difflib, json, os, random, re, subprocess, sys, urllib.request, wave
from pathlib import Path
import numpy as np
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); VV = os.environ.get("VOICEVOX_URL", "http://127.0.0.1:50021"); KEY = os.environ.get("GEMINI_API_KEY"); SR = 24000
script = json.load(open("docs/projects/geo3d/data/g1v2_rev3/script.json"))
def sents(t): return [s for s in re.findall(r"[^。！？]+[。！？]?", t) if s.strip()]
S = sents(script["sections"][5]["narration"])[:7]   # intro of the climax .. summit sentence (about 30-35 s)
TEXT = "".join(S); usage = []
def http(url, data=None, headers=None, timeout=300):
    req = urllib.request.Request(url, data=data, headers=headers or {}); return urllib.request.urlopen(req, timeout=timeout).read()
def vv_speakers(): return json.loads(http(VV + "/speakers"))
def vv_id(name, style):
    for s in vv_speakers():
        if s["name"] == name:
            for x in s["styles"]:
                if x["name"] == style: return x["id"]
    raise SystemExit(f"no voice {name}/{style}")
def silence(sec): return np.zeros(int(sec * SR), np.int16)
def read_wav(b):
    p = out / "_t.wav"; p.write_bytes(b); subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "s16le", str(out / "_t.raw")], check=True); return np.frombuffer((out / "_t.raw").read_bytes(), np.int16)
def vv_sample(spk, plan):
    """plan: list of (speed, pre_pause, intonation) per sentence"""
    parts = []
    for s, (sp, pre, inton) in zip(S, plan):
        q = json.loads(http(f"{VV}/audio_query?text={urllib.request.quote(s)}&speaker={spk}", data=b"", headers={}))
        q["speedScale"] = sp; q["intonationScale"] = inton; q["prePhonemeLength"] = 0.05; q["postPhonemeLength"] = 0.05
        w = http(f"{VV}/synthesis?speaker={spk}", data=json.dumps(q).encode(), headers={"Content-Type": "application/json"}); parts += [silence(pre), read_wav(w)]
    return np.concatenate(parts)
def gemini_sample(voice, style):
    body = {"model": "gemini-3.8-flash-tts", "input": [{"type": "user_input", "content": [{"type": "text", "text": TEXT, "annotations": [{"type": "speech_metadata", "style": style}]}]}], "response_format": {"type": "audio"}, "generation_config": {"speech_config": [{"voice": voice}]}}
    r = json.loads(http("https://generativelanguage.googleapis.com/v1beta/interactions", data=json.dumps(body).encode(), headers={"x-goog-api-key": KEY, "Content-Type": "application/json"}))
    usage.append({"voice": voice, "usage": r.get("usage")}); au = [c for st in r.get("steps", []) if st.get("type") == "model_output" for c in st.get("content", []) if c.get("type") == "audio"]
    d = base64.b64decode(au[-1]["data"]); mime = au[-1].get("mime_type", "")
    if d[:4] == b"RIFF": return read_wav(d)
    return np.frombuffer(d, np.int16)   # raw L16 24 kHz assumed (recorded in meta)
V_PLAN_CONST = [(0.95, 0.25, 1.0)] * len(S)
# tempo-curve plan (ki-sho-ten-ketsu): section-4 tail -> longer breath before the climax intro; ascent sentences slightly faster/more intonation; summit and the close slower with longer pauses
V_PLAN_CURVE = [(0.92, 0.0, 1.05), (0.9, 0.6, 1.05), (0.9, 0.5, 1.05), (1.0, 0.3, 1.15), (1.0, 0.25, 1.15), (0.9, 0.5, 1.1), (0.86, 0.9, 1.1)]
STYLE = "落ち着いた低めの声で、ドキュメンタリー番組のナレーションのように、ゆっくり丁寧に語る。重要な数字の前で少し間を置き、最後の一文は力強く、ゆっくりと。"
def plan(speed, pause, inton=1.0): return [(speed, 0.0 if k == 0 else pause, inton) for k in range(len(S))]
STY_STD = STYLE
STY_FAST = "落ち着いた低めの声で、ドキュメンタリー番組のナレーションのように、やや速めのテンポで歯切れよく語る。間は短め。最後の一文だけ力強く。"
STY_SLOW = "落ち着いた低めの声で、ドキュメンタリー番組のナレーションのように、かなりゆっくり、噛みしめるように語る。文と文の間は長めに取り、重要な数字の前では特に間を置く。最後の一文は力強く、ゆっくりと。"
CAND = {"01_aoyama_std": lambda: vv_sample(vv_id("青山龍星", "ノーマル"), plan(0.95, 0.25)), "02_aoyama_slow": lambda: vv_sample(vv_id("青山龍星", "ノーマル"), plan(0.85, 0.65)), "03_aoyama_fast": lambda: vv_sample(vv_id("青山龍星", "ノーマル"), plan(1.05, 0.12)),
        "04_kurono_std": lambda: vv_sample(vv_id("玄野武宏", "ノーマル"), plan(0.95, 0.25)), "05_gemini_charon_std": lambda: gemini_sample("Charon", STY_STD), "06_gemini_charon_slow": lambda: gemini_sample("Charon", STY_SLOW),
        "07_gemini_rasalgethi_std": lambda: gemini_sample("Rasalgethi", STY_STD), "08_gemini_sadaltager_std": lambda: gemini_sample("Sadaltager", STY_STD)}
tmp = {}
for k, f in CAND.items():
    if "gemini" in k and not KEY: continue
    try: tmp[k] = f(); print("ok", k, len(tmp[k]) / SR, "s", flush=True)
    except Exception as e: print("FAIL", k, str(e)[:300], flush=True)
def save(name, a):
    p = out / f"{name}_raw.wav"
    with wave.open(str(p), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.astype("<i2").tobytes())
    n = out / f"{name}.wav"; subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(p), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", str(SR), "-ac", "1", str(n)], check=True); return n
def metrics(path, dur_chars):
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)], capture_output=True, text=True).stdout)
    sd = subprocess.run(["ffmpeg", "-v", "info", "-i", str(path), "-af", "silencedetect=n=-40dB:d=0.25", "-f", "null", "-"], capture_output=True, text=True).stderr
    sil = [float(x) for x in re.findall(r"silence_duration: ([\d.]+)", sd)]
    ln = subprocess.run(["ffmpeg", "-v", "info", "-i", str(path), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr; lu = re.findall(r"I:\s+(-?[\d.]+) LUFS", ln)
    return {"seconds": round(d, 1), "chars_per_sec_incl_pauses": round(dur_chars / d, 2), "pauses_ge_0.25s": len(sil), "pause_total_s": round(sum(sil), 1), "pause_max_s": round(max(sil), 2) if sil else 0, "lufs": float(lu[-1]) if lu else None}
def asr(path):
    if not KEY: return None
    a = base64.b64encode(Path(path).read_bytes()).decode()
    body = {"contents": [{"parts": [{"inline_data": {"mime_type": "audio/wav", "data": a}}, {"text": "この音声を日本語で、聞こえた通りに書き起こしてください。数字は算用数字、句読点は付けてください。書き起こしのみ出力。"}]}]}
    r = json.loads(http(f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key={KEY}", data=json.dumps(body).encode(), headers={"Content-Type": "application/json"}))
    usage.append({"asr": str(path), "usage": r.get("usageMetadata")}); t = r["candidates"][0]["content"]["parts"][0]["text"].strip(); norm = lambda x: re.sub(r"[、。，．,.\s「」]", "", x.replace("m", "メートル").replace("+", "プラス").replace("-", "マイナス").replace("1本", "一本").replace(",", ""))
    return {"text": t, "similarity_to_script": round(difflib.SequenceMatcher(None, norm(TEXT), norm(t)).ratio(), 3)}
names = list(tmp); random.Random(2026).shuffle(names); key = {}; rep = {}
for i, n in enumerate(names, 1):
    p = save(n, tmp[n]); key[i] = n; rep[n] = {"sample_no": i, **metrics(p, len(TEXT))}; rep[n]["asr"] = asr(p)
# one phone-friendly mp4: announcer (VOICEVOX 春日部つむぎ) + number card
ann = vv_id("春日部つむぎ", "ノーマル"); lst = []
for i, n in enumerate(names, 1):
    q = json.loads(http(f"{VV}/audio_query?text={urllib.request.quote(f'サンプル{i}です')}&speaker={ann}", data=b"")); q["speedScale"] = 1.0
    a = read_wav(http(f"{VV}/synthesis?speaker={ann}", data=json.dumps(q).encode(), headers={"Content-Type": "application/json"})); body = read_wav((out / f"{n}.wav").read_bytes())
    seg = np.concatenate([silence(0.3), a, silence(0.8), body, silence(2.0)]); wp = out / f"seg{i}.wav"
    with wave.open(str(wp), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(seg.astype("<i2").tobytes())
    mp = out / f"seg{i}.mp4"; font = "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf"; (out / f"t{i}.txt").write_text(f"サンプル {i}", encoding="utf-8")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"color=c=black:s=1280x720:r=24:d={len(seg) / SR:.2f}", "-i", str(wp), "-vf", f"drawtext=fontfile={font}:textfile={out / f't{i}.txt'}:fontsize=140:fontcolor=white:x=(w-text_w)/2:y=(h-text_h)/2", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-shortest", str(mp)], check=True); lst.append(f"file '{mp.resolve()}'\n")
(out / "l.txt").write_text("".join(lst)); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(out / "l.txt"), "-c", "copy", str(out / "g1_voice_samples.mp4")], check=True)
json.dump({"text": TEXT, "chars": len(TEXT), "answer_key": key, "metrics": rep, "usage": usage, "gemini_style": STYLE, "tempo_plan_curve": V_PLAN_CURVE}, open(out / "samples_report.json", "w"), ensure_ascii=False, indent=1); print(json.dumps({"key": key, "metrics": {k: {kk: vv for kk, vv in v.items() if kk != 'asr'} for k, v in rep.items()}}, ensure_ascii=False))
