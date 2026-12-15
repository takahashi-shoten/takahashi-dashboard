"""Make AI-picked reel moments cut at natural pauses instead of mid-sentence / mid-action (ffmpeg only, no API cost).

Why: the 2026-11-28 self-check found that only 7 of 16 AI-picked moments ended at a finished action. This module (1) snaps start/end to speech pauses found by
ffmpeg `silencedetect` on the shop's OWN footage, and (2) keeps only moments that two independent AI runs both picked (consensus).
Not yet verified on real salon footage (only synthetic audio in tests)."""
import re
import subprocess

from .reel_moments import mmss


def silences(path, noise_db=-35, min_len=0.35):
    """[(start, end)] of silent intervals in seconds, from ffmpeg silencedetect (audio track)."""
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-vn", "-af", f"silencedetect=noise={noise_db}dB:d={min_len}", "-f", "null", "-"],
                       capture_output=True, text=True)
    out, cur = [], None
    for line in p.stderr.splitlines():
        a = re.search(r"silence_start: (-?[\d.]+)", line)
        b = re.search(r"silence_end: ([\d.]+)", line)
        if a:
            cur = max(0.0, float(a.group(1)))
        elif b and cur is not None:
            out.append((cur, float(b.group(1))))
            cur = None
    if cur is not None:  # silence runs to the end of the file
        out.append((cur, float("inf")))
    return out


def snap(start, end, sil, tail=0.25, max_extend=8.0, max_back=4.0, pad_if_none=1.5):
    """Return (start, end, note). End: if already inside a silence keep it; else move to the next silence start within max_extend (+tail).
    Start: move back to the latest silence end within max_back (-0.2)."""
    note = []
    new_end = None
    for s, e in sil:
        if s <= end <= e:
            new_end, note = end, note + ["end_in_pause"]
            break
    if new_end is None:
        nxt = [s for s, e in sil if end < s <= end + max_extend]
        if nxt:
            new_end, note = min(nxt) + tail, note + ["end_snapped"]
        else:
            new_end, note = end + pad_if_none, note + ["end_padded_no_pause"]
    new_start = start
    inside = any(s <= start <= e for s, e in sil)
    if not inside:
        prev = [e for s, e in sil if start - max_back <= e <= start]
        if prev:
            new_start, note = max(prev) - 0.2, note + ["start_snapped"]
        else:
            note = note + ["start_unchanged_no_pause"]
    return max(0.0, new_start), new_end, note


def snap_moments(moments, sil, max_len=45.0):
    """Apply snap() to moments with 'start'/'end' as MM:SS. Adds start_s/end_s (floats) and snap notes; drops moments that become longer than max_len."""
    res = []
    for m in moments:
        a, b = mmss(m.get("start")), mmss(m.get("end"))
        if a is None or b is None:
            continue
        s, e, note = snap(a, b, sil)
        if e - s <= max_len:
            res.append(dict(m, start_s=round(s, 2), end_s=round(e, 2), snap=note))
    return res


def consensus(run_a, run_b, tol=4.0):
    """Keep moments from run_a whose start AND end are within tol seconds of some moment in run_b (both runs picked it)."""
    keep = []
    for m in run_a:
        a, b = mmss(m.get("start")), mmss(m.get("end"))
        if a is None or b is None:
            continue
        for n in run_b:
            c, d = mmss(n.get("start")), mmss(n.get("end"))
            if c is not None and d is not None and abs(a - c) <= tol and abs(b - d) <= tol:
                keep.append(m)
                break
    return keep
