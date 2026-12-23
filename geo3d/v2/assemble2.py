"""Assemble G1 v2: concat chunk videos, mix narration+BGM(+whoosh at line starts), burn subtitles (1080p), encode, quality V1-V10 partial (auto ones).
Usage: assemble2.py WORKDIR SCRIPT.json REVIEW.json OUTDIR  (WORKDIR: timing.json subs.srt sec{i}.wav chunk*.mp4 bgm.wav)"""
import glob, json, os, re, subprocess, sys
from pathlib import Path
def run(c): return subprocess.run(c, check=True, capture_output=True, text=True)
def dur(p): return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]).stdout)
def main(w, script_p, review_p, out):
    w, out = Path(w), Path(out); out.mkdir(parents=True, exist_ok=True); tim = json.load(open(w / "timing.json")); script = json.load(open(script_p)); n = len(tim["sections"])
    chunks = sorted(glob.glob(str(w / "chunk*.mp4")), key=lambda p: int(re.findall(r"chunk(\d+)", p)[0]))
    (w / "v.txt").write_text("".join(f"file '{Path(c).resolve()}'\n" for c in chunks)); (w / "a.txt").write_text("".join(f"file '{(w / f'sec{i}.wav').resolve()}'\n" for i in range(n)))
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(w / "a.txt"), "-c:a", "pcm_s16le", str(w / "voice.wav")])
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(w / "v.txt"), "-c", "copy", str(w / "video_raw.mp4")])
    # voice loudnorm first, then BGM ducked by sidechain compression so narration stays on top; BGM base level ~ -22 dB under voice
    from PIL import Image as _I
    import numpy as _np
    gh = 130; al = (_np.linspace(0, 1, gh) ** 1.4 * 200).astype(_np.uint8); band = _np.zeros((gh, 1920, 4), _np.uint8); band[..., 3] = al[:, None]; _I.fromarray(band, "RGBA").save(w / "band.png")
    fc = "[0:a]loudnorm=I=-16:TP=-1.5:LRA=11,asplit=2[v][vs];[1:a]volume=0.55[b];[b][vs]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=500[bd];[3:a]volume=0.8[sx];[v][bd][sx]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95[a]"
    VID = os.environ.get("GEO3D_ID", "G1v24"); final = out / f"{VID}_final.mp4"; style = "FontName=IPAGothic,FontSize=16,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BackColour=&H99000000,BorderStyle=3,Outline=1,Shadow=0,MarginV=60,Alignment=2"
    (w / "credit.txt").write_text("標高データ: SRTM/GMTED2010・ETOPO1 (AWS Terrain Tiles)  地形の縦方向は強調(倍率は画面左上に表示、最大1.8倍)", encoding="utf-8")
    font = "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf"
    credit = f"drawtext=fontfile={font}:textfile={w / 'credit.txt'}:fontsize=22:fontcolor=white@0.92:box=1:boxcolor=black@0.40:boxborderw=8:x=24:y=h-48"
    def enc(dst, with_band):
        grade = "eq=brightness=-0.10:contrast=1.2:gamma=0.92:saturation=1.15,vignette=PI/5,split[a0][b0];[b0]crop=iw:ih*0.28:0:ih*0.72,hqdn3d=3:3:8:8[bb];[a0][bb]overlay=0:H*0.72"
        chain = f"[2:v]{grade}[g];" + (f"[g][4:v]overlay=0:H-{gh}[gb];[gb]" if with_band else "[g]") + f"subtitles={w / 'subs.srt'}:force_style='{style}',{credit}[vv]"
        run(["ffmpeg", "-y", "-v", "error", "-i", str(w / "voice.wav"), "-i", str(w / "bgm.wav"), "-i", str(w / "video_raw.mp4"), "-i", str(w / "sfx.wav"), "-i", str(w / "band.png"), "-filter_complex", fc + ";" + chain,
             "-map", "[vv]", "-map", "[a]", "-c:v", "libx264", "-crf", "19", "-maxrate", "6M", "-bufsize", "12M", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", str(dst)])
    enc(final, True); enc(out / f"{VID}_noband.mp4", False)
    q = {}; vd, ad = dur(final), dur(w / "voice.wav"); pr = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(final)]).stdout); vs = [s for s in pr["streams"] if s["codec_type"] == "video"][0]
    q["V1"] = {"ok": vs["height"] == 1080 and eval(vs["r_frame_rate"]) >= 24 and (final.stat().st_size * 8 / vd / 1e6) >= 3.0, "res": f"{vs['width']}x{vs['height']}", "fps": vs["r_frame_rate"], "mbps": round(final.stat().st_size * 8 / vd / 1e6, 2), "size_mb": round(final.stat().st_size / 1e6, 1)}
    q["V0_length"] = {"ok": float(os.environ.get("GEO3D_MINLEN", "360")) <= vd <= float(os.environ.get("GEO3D_MAXLEN", "480")), "seconds": round(vd, 1)}; q["audio_video_sync"] = {"ok": abs(dur(w / "video_raw.mp4") - ad) <= 1.0}
    ln = run(["ffmpeg", "-v", "info", "-i", str(final), "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"]).stderr; m = re.findall(r"I:\s+(-?[\d.]+) LUFS", ln); q["loudness"] = {"ok": bool(m) and -19 <= float(m[-1]) <= -13, "lufs": float(m[-1]) if m else None}
    fz = run(["ffmpeg", "-v", "info", "-i", str(final), "-vf", "freezedetect=n=-60dB:d=5", "-an", "-f", "null", "-"]).stderr; q["no_freeze"] = {"ok": "freeze_start" not in fz}
    sj = json.dumps(tim, ensure_ascii=False); cuts = [float(x) for x in re.findall(r"scene:(\d+\.\d+)", run(["ffmpeg", "-v", "info", "-i", str(final), "-vf", "select='gt(scene,0.35)',showinfo", "-an", "-f", "null", "-"]).stderr.replace("pts_time:", "scene:"))]
    q["cuts_detected"] = {"count": len(cuts), "median_interval_s": (round(float(sorted([b - a for a, b in zip(cuts, cuts[1:])])[len(cuts) // 2]), 2) if len(cuts) > 2 else None), "note": "AI-measured, camera moves can be missed"}
    q["pass_all_auto"] = all(v["ok"] for v in q.values() if isinstance(v, dict) and "ok" in v); json.dump(q, open(out / "quality.json", "w"), ensure_ascii=False, indent=1)
    title = os.environ.get("GEO3D_TITLE", "なぜ富士山のすぐ隣に、日本一深い湾があるのか? 約6,000mの落差を3D地形で見る"); vname = tim["speaker"].split("(")[0]
    desc = script["description"].strip() + f"\n\n【AI利用の開示】台本はAIが作成し、ウェブ検索で事実確認して修正しています。音声は音声合成(VOICEVOX:{vname})、BGMと効果音は自作、映像は公開標高データから自作した3Dアニメーションです。\n【出典】United States 3DEP (formerly NED) and global GMTED2010 and SRTM terrain data courtesy of the U.S. Geological Survey. / Global ETOPO1 terrain data: U.S. National Oceanic and Atmospheric Administration. 標高データはAWS Terrain Tiles(Mapzen Terrain Tiles)経由。\n【表現について】地形は縦方向を強調して表示しています(場面により約1.0〜1.8倍。倍率は画面左上に表示)。表示している標高・水深は概数で、地図データ上の値と公式値で差があります。\nVOICEVOX:{vname}"
    (out / "description.txt").write_text(desc, encoding="utf-8"); (out / "title.txt").write_text(title, encoding="utf-8"); print(json.dumps(q, ensure_ascii=False))
if __name__ == "__main__": main(*sys.argv[1:5])
