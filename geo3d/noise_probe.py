"""Measure flicker/noise by band: bottom 20% vs rest, 1080p source vs mobile re-encode. Usage: noise_probe.py SRC.mp4 MOBILE.mp4 OUT.json
Metrics (per video, 5 windows x 12 consecutive frames at 720p-scaled gray): temporal_diff = mean |f[t+1]-f[t]| in band; isolated_bright = count of pixels brighter than all 8 neighbours by >40 (dot noise) per frame."""
import json, os, subprocess, sys
import numpy as np
W, H = 1280, 720
def frames(path, ss, n=12):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), "-i", path, "-frames:v", str(n), "-vf", f"scale={W}:{H}:flags=area,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
def iso(f):
    c = f[1:-1, 1:-1]; nb = np.stack([f[:-2, :-2], f[:-2, 1:-1], f[:-2, 2:], f[1:-1, :-2], f[1:-1, 2:], f[2:, :-2], f[2:, 1:-1], f[2:, 2:]]).max(0)
    return (c - nb > 40)
def main(a, b, out):
    res = {}
    for name, p in (("src_1080p", a), ("mobile_720p", b)):
        rows = []
        for ss in [float(x) for x in os.environ.get('TIMES', '30,100,150,200,280').split(',')]:
            f = frames(p, ss); d = np.abs(np.diff(f, axis=0)); cut = int(H * 0.8); m = iso(f[0])
            rows.append({"t": ss, "tdiff_bottom20": round(float(d[:, cut:].mean()), 3), "tdiff_rest": round(float(d[:, :cut].mean()), 3), "tdiff_median_bottom20": round(float(np.median(d[:, cut:].mean(axis=(1, 2)))), 3), "tdiff_median_rest": round(float(np.median(d[:, :cut].mean(axis=(1, 2)))), 3), "tdiff_bottom_last3rows_text": round(float(d[:, H - 40:].mean()), 3),
                         "hf_bottom20": round(float(np.abs(np.diff(f[0], 2, axis=0))[cut:].mean()), 3), "hf_rest": round(float(np.abs(np.diff(f[0], 2, axis=0))[:cut].mean()), 3),
                         "isolated_bright_total": int(m.sum()), "isolated_bright_bottom20": int(m[cut - 1:].sum())})
        res[name] = rows
    json.dump(res, open(out, "w"), indent=1); print(json.dumps(res))
if __name__ == "__main__": main(*sys.argv[1:4])
