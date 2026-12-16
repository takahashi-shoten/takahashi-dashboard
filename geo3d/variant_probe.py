"""Compare encodes by band. Usage: variant_probe.py OUT.json name=path [name=path ...]  (TIMES env). Bottom band = lowest 10% of the frame at 1280x720-scaled gray.
Metrics per time (12 consecutive frames): iso_bottom10 = isolated bright pixels in frame 0 bottom 10%; tmed_bottom10 = median over frame pairs of mean |diff| in the bottom 10%; tmax_bottom10 = max; (credit text + terrain)."""
import json, os, subprocess, sys
import numpy as np
W, H = 1280, 720
def frames(path, ss, n=12):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), "-i", path, "-frames:v", str(n), "-vf", f"scale={W}:{H}:flags=area,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
def iso(f):
    c = f[1:-1, 1:-1]; nb = np.stack([f[:-2, :-2], f[:-2, 1:-1], f[:-2, 2:], f[1:-1, :-2], f[1:-1, 2:], f[2:, :-2], f[2:, 1:-1], f[2:, 2:]]).max(0); return c - nb > 40
def main(out, *pairs):
    res = {}; times = [float(x) for x in os.environ.get("TIMES", "3,10,20,45,120,170").split(",")]; cut = int(H * 0.90)
    for pr in pairs:
        name, p = pr.split("=", 1); rows = []
        for ss in times:
            f = frames(p, ss); d = np.abs(np.diff(f, axis=0))[:, cut:]; per = d.mean(axis=(1, 2))
            rows.append({"t": ss, "iso_bottom10": int(iso(f[0])[cut - 1:].sum()), "tmed_bottom10": round(float(np.median(per)), 3), "tmax_bottom10": round(float(per.max()), 3), "size_mb": round(os.path.getsize(p) / 1e6, 1)})
        res[name] = rows
    json.dump(res, open(out, "w"), indent=1); print(json.dumps(res))
if __name__ == "__main__": main(*sys.argv[1:])
