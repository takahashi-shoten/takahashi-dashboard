"""Mechanical checks + timed run for finished reels (beauty_sns). No API calls, no cost.

check_reel(video, spec): deterministic checks that replace part of the human review (docs/projects/beauty_sns/REEL_KIT.md §4):
  resolution/fps/duration, telop length (<=11 full-width chars/line), AI-generated label present when the spec marks AI imagery, black or frozen frames.
NOT mechanised here (needs a model or a person): factual accuracy of the content (obi/kitsuke), up-to-date prices/booking info, faces or other people in frame.
run_job(spec_path, log_csv): builds the reel with footage_short, runs the checks, measures wall-clock seconds, appends one row to the finishing log.
Usage: python -m studio.reel_check spec.json [log.csv]"""
import csv
import json
import re
import subprocess
import sys
import time
from datetime import date
from pathlib import Path

from . import footage_short

MAX_TELOP_CHARS = 11
AI_LABEL = "AI生成"
LOG_COLUMNS = ["job_id", "date", "kind", "source", "clips_in", "output_seconds", "ai_run_seconds", "human_check_min", "rework_count",
               "failure_point", "automatable_step", "posted_by_shop", "measured_or_estimate"]


def _ff(args):
    return subprocess.run(args, capture_output=True, text=True)


def probe(video):
    r = _ff(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate:format=duration", "-of", "json", str(video)])
    d = json.loads(r.stdout)
    st, num, den = d["streams"][0], *d["streams"][0]["r_frame_rate"].split("/")
    return {"width": st["width"], "height": st["height"], "fps": float(num) / float(den), "duration": float(d["format"]["duration"])}


def _frames_issue(video):
    """Black segments (blackdetect) and frozen segments (freezedetect), excluding the closing card which is static by design."""
    r = _ff(["ffmpeg", "-hide_banner", "-i", str(video), "-vf", "blackdetect=d=0.5:pix_th=0.05,freezedetect=n=0.001:d=3.5", "-an", "-f", "null", "-"])
    return re.findall(r"black_start:([\d.]+)", r.stderr), re.findall(r"freeze_start: ([\d.]+)", r.stderr)


def scene_starts(spec):
    """Start time (s) of each clip on the OUTPUT timeline, from the spec alone (stills: 'seconds'; videos: (end-start)/speed; crossfade 'xfade' overlaps scenes)."""
    xf, t, starts = float(spec.get("xfade", 0)), 0.0, []
    for c in spec.get("clips", []):
        starts.append(round(t, 3))
        if "seconds" in c:
            d = float(c["seconds"])
        else:
            d = (float(c.get("end", 0)) - float(c.get("start", 0))) / float(c.get("speed", 1.0)) if c.get("end") is not None else 0.0
        t += d - xf
    return starts


def telop_boundary_crossings(spec, tol=0.1):
    """Telops (non-top) whose on-screen span runs past the start of the next scene: the caption then describes the wrong picture (found by the Gemini reviewer, 2026-12-04)."""
    starts, out = scene_starts(spec)[1:], []
    for t in spec.get("telops", []):
        if t.get("style") == "top":
            continue
        a, b = float(t["at"]), float(t["at"]) + float(t["dur"])
        for s in starts:
            if a < s - tol and b > s + tol:
                out.append((t["text"], s))
    return out


def check_reel(video, spec):
    """Returns {'ok': bool, 'problems': [str], 'info': {...}}."""
    problems, info = [], probe(video)
    if (info["width"], info["height"]) != (1080, 1920):
        problems.append(f"resolution {info['width']}x{info['height']} (need 1080x1920)")
    if not 29 <= info["fps"] <= 31:
        problems.append(f"fps {info['fps']:.1f} (need ~30)")
    if info["duration"] > footage_short.MAX_SECONDS:
        problems.append(f"duration {info['duration']:.1f}s > {footage_short.MAX_SECONDS:.0f}s")
    if info["duration"] < 5:
        problems.append(f"duration {info['duration']:.1f}s < 5s")
    for t in spec.get("telops", []):
        if len(t["text"]) > MAX_TELOP_CHARS and t.get("style") != "top":
            problems.append(f"telop too long ({len(t['text'])} chars): {t['text']}")
    for text, s0 in telop_boundary_crossings(spec):
        problems.append(f"telop '{text}' runs past the scene change at {s0:.1f}s")
    if spec.get("cta") and len(spec["cta"]) > 16:
        problems.append(f"cta too long ({len(spec['cta'])} chars)")
    if any(Path(str(c["path"])).suffix.lower() in (".png", ".jpg", ".jpeg") and "kitsuke_demo" in str(c["path"]) for c in spec.get("clips", [])):
        if not any(AI_LABEL in t["text"] for t in spec.get("telops", [])):
            problems.append("AI-generated imagery used but no 'AI生成' label in telops")
    black, freeze = _frames_issue(video)
    if black:
        problems.append(f"black frames at {black}")
    if freeze:
        problems.append(f"frozen video at {freeze}")
    info.update(black_starts=black, freeze_starts=freeze)
    return {"ok": not problems, "problems": problems, "info": info}


def run_job(spec_path, log_csv=None, source="mock"):
    spec_path = Path(spec_path).resolve()
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    t0 = time.perf_counter()
    import os
    cwd = os.getcwd()
    os.chdir(spec_path.parent)
    try:
        out = footage_short.build(spec)
    finally:
        os.chdir(cwd)
    build_s = time.perf_counter() - t0
    res = check_reel(out, spec)
    total_s = time.perf_counter() - t0
    row = {"job_id": spec_path.stem, "date": date.today().isoformat(), "kind": "reel", "source": source, "clips_in": len(spec["clips"]),
           "output_seconds": round(res["info"]["duration"], 1), "ai_run_seconds": round(total_s, 1), "human_check_min": "", "rework_count": "",
           "failure_point": "; ".join(res["problems"]), "automatable_step": "", "posted_by_shop": "", "measured_or_estimate": "実測(AI実行のみ。人の確認は未記入)"}
    if log_csv:
        p = Path(log_csv)
        new = not p.exists() or p.stat().st_size == 0
        with p.open("a", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=LOG_COLUMNS)
            if new:
                w.writeheader()
            w.writerow(row)
    return {"video": str(out), "build_seconds": round(build_s, 1), "total_seconds": round(total_s, 1), **res}


if __name__ == "__main__":
    r = run_job(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    sys.exit(0 if r["ok"] else 1)
