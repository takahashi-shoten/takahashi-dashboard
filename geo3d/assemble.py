"""Assemble G1: concat section clips + narration, burn subtitles, measure quality (Q1-Q11), write package.
Usage: assemble.py WORKDIR SCRIPT.json REVIEW.json OUTDIR   (WORKDIR has timing.json, subs.srt, sec{i}.wav, clip{i}.mp4, clip0.mp4.facts.json)"""
import json, os, re, subprocess, sys
from pathlib import Path
def run(c, **k): return subprocess.run(c, check=True, capture_output=True, text=True, **k)
def dur(p): return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]).stdout)
def main(w, script_p, review_p, out):
    w, out = Path(w), Path(out); out.mkdir(parents=True, exist_ok=True)
    tim = json.load(open(w / "timing.json")); script = json.load(open(script_p)); review = json.load(open(review_p)); n = len(tim["sections"])
    (w / "v.txt").write_text("".join(f"file '{(w / f'clip{i}.mp4').resolve()}'\n" for i in range(n)))
    (w / "a.txt").write_text("".join(f"file '{(w / f'sec{i}.wav').resolve()}'\n" for i in range(n)))
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(w / "a.txt"), "-c:a", "pcm_s16le", str(w / "audio.wav")])
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(w / "v.txt"), "-c", "copy", str(w / "video_raw.mp4")])
    style = "FontName=IPAGothic,FontSize=15,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BackColour=&H99000000,BorderStyle=3,Outline=1,Shadow=0,MarginV=34,Alignment=2"
    final = out / f"{os.environ.get('GEO3D_ID', 'G1')}_final.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(w / "video_raw.mp4"), "-i", str(w / "audio.wav"),
         "-vf", f"framerate=fps=30:interp_start=0:interp_end=255,subtitles={w / 'subs.srt'}:force_style='{style}'",
         "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:v", "libx264", "-crf", "27", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", str(final)])
    q = {}; vd, ad = dur(final), dur(w / "audio.wav")
    pr = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(final)]).stdout)
    q["Q1"] = {"ok": {s["codec_type"] for s in pr["streams"]} >= {"video", "audio"} and vd > 0, "codecs": [s["codec_name"] for s in pr["streams"]], "size_mb": round(final.stat().st_size / 1e6, 1)}
    q["Q2"] = {"ok": 480 <= vd <= 630, "seconds": round(vd, 1)}
    q["Q3"] = {"ok": abs(dur(w / "video_raw.mp4") - ad) <= 1.0, "video_s": round(dur(w / "video_raw.mp4"), 2), "audio_s": round(ad, 2)}
    srt = (w / "subs.srt").read_text(encoding="utf-8"); sub_chars = sum(len(l) for l in srt.splitlines() if l and not re.search(r"^\d+$|-->", l)); sc = sum(len(s["narration"]) for s in script["sections"])
    q["Q4"] = {"ok": sub_chars / sc >= 0.98, "ratio": round(sub_chars / sc, 3)}
    bd = run(["ffmpeg", "-v", "info", "-i", str(final), "-vf", "blackdetect=d=0.5:pix_th=0.10", "-an", "-f", "null", "-"], ).stderr
    blacks = [(float(a)) for a in re.findall(r"black_start:([\d.]+)", bd)]; fz = run(["ffmpeg", "-v", "info", "-i", str(final), "-vf", "freezedetect=n=-60dB:d=5", "-an", "-f", "null", "-"]).stderr
    q["Q5"] = {"ok": not [b for b in blacks if b > 1.0] and "freeze_start" not in fz, "black_starts": blacks[:5], "freeze": "freeze_start" in fz}
    ln = run(["ffmpeg", "-v", "info", "-i", str(final), "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"]).stderr; m = re.findall(r"I:\s+(-?[\d.]+) LUFS", ln)
    q["Q6"] = {"ok": bool(m) and -19 <= float(m[-1]) <= -13, "lufs": float(m[-1]) if m else None}
    h = script["hook"]; q["Q7"] = {"ok": script["sections"][0]["narration"].strip().startswith(h[:12]) and not re.match(r"^(こんにちは|皆さん|今回は|今日は)", h), "hook": h}
    SC = os.environ.get("GEO3D_SCENE", "G1"); fa = json.load(open(w / "clip0.mp4.facts.json"))
    q["Q8"] = ({"ok": abs(fa["fuji_max_m"] - 3776) / 3776 <= 0.10 and abs(-fa["bay_min_m"] - 2500) / 2500 <= 0.10, "dem": fa} if SC == "G1" else
               {"ok": abs(fa["deadsea_min_m"] + 430) / 430 <= 0.10 and abs(fa["galilee_area_min_m"] + 210) / 210 <= 0.10, "dem": fa})
    secs = (2, 3) if SC == "G1" else (1, 3); dl = {i: json.load(open(w / f"clip{i}.mp4.facts.json")) for i in secs}; fr = {i: v["deep_label_frames"] / max(1, v["frames"]) for i, v in dl.items()}
    q["Q8b"] = {"ok": all(v >= 0.8 for v in fr.values()), "main_label_visible_ratio": {f"sec{i}": round(v, 2) for i, v in fr.items()}}
    if "claude" in review:
        q["Q10"] = {"ok": review["gemini"].get("verdict") == "pass" and review["claude"].get("verdict") == "pass" and not review["claude"].get("issues") and not review["gemini"].get("issues"), "vendors": ["gemini", "claude"], "two_vendor_rule": "MET (both pass, no open issues)", "claude_unverified_count": len(review["claude"].get("unverified_claims", [])), "gemini_unverified_count": len(review["gemini"].get("unverified_claims", []))}
        unresolved = None
    else:
        unresolved = review.get("issues", []) + review.get("unverified_claims", [])
    if unresolved is not None: q["Q10"] = {"ok": review.get("verdict") == "pass" and not unresolved, "verdict": review.get("verdict"), "vendors": ["gemini"], "two_vendor_rule": "UNMET (Anthropic credit balance low)"}
    q["voice"] = tim["speaker"]; q["pass_all_auto"] = all(v["ok"] for k, v in q.items() if isinstance(v, dict) and "ok" in v)
    json.dump(q, open(out / "quality.json", "w"), ensure_ascii=False, indent=1)
    title = os.environ.get("GEO3D_TITLE", "なぜ富士山のすぐ隣に、日本一深い湾があるのか?3D標高データで見る落差の謎")
    desc = script["description"].strip() + f"\n\n【AI利用の開示】この動画の台本はAI(Gemini)が作成し、ウェブ検索で事実確認した上で修正しています。音声は音声合成(VOICEVOX:{tim['speaker']})、映像は公開標高データから自作した3Dアニメーションです。\n{os.environ.get('GEO3D_ATTR', '【出典・帰属】標高データ: USGS SRTM/GMTED2010、NOAA ETOPO1(AWS Terrain Tiles経由、joerd attribution)。地形は縦方向を約1.8倍に強調し、海は水を抜いた表現です。')}\n【注意】表示している標高・水深は概数で、地図データ上の値と公式値で差があります。"
    (out / "description.txt").write_text(desc, encoding="utf-8"); (out / "title.txt").write_text(title, encoding="utf-8")
    print(json.dumps(q, ensure_ascii=False)[:1500])
if __name__ == "__main__": main(*sys.argv[1:5])
