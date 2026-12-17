"""Self-made sound effects (no third-party rights): whoosh at data-line starts, deep hit + chime at the climax end. Usage: sfx.py TIMING.json OUT.wav"""
import json, sys, wave
import numpy as np
SR = 44100
def ma(x, k): c = np.cumsum(np.insert(x, 0, 0.0)); return np.pad((c[k:] - c[:-k]) / k, (0, k - 1))
def main(tp, out, cfg=None):
    cfg = json.loads(cfg) if cfg else {"whoosh": [[2, "直線距離"], [3, "駿河トラフ"], [5, "上昇を開始"]], "hit": [5, "日本最高峰"]}
    t = json.load(open(tp)); n = int((t["total_seconds"] + 1) * SR); y = np.zeros(n); rng = np.random.default_rng(3)
    def find(sec, key, end=False):
        for s in t["sections"][sec]["sentences"]:
            if key in s["text"]: return s["end"] if end else s["start"]
    def whoosh(t0, d=1.3, amp=0.5):
        m = int(d * SR); a = int(t0 * SR); x = rng.standard_normal(m); k = np.linspace(40, 6, m).astype(int); lp = np.empty(m)
        for q in (40, 20, 10, 6):
            pass
        sm = ma(x, 8) - ma(x, 60); env = np.sin(np.linspace(0, np.pi, m)) ** 2; seg = sm * env * amp * 3
        e = min(n, a + m); y[a:e] += seg[:e - a]
    def hit(t0, amp=0.7):
        a = int(t0 * SR); d = np.arange(int(1.6 * SR)) / SR; seg = np.sin(2 * np.pi * (55 + 40 * np.exp(-d * 6)) * d) * np.exp(-d * 3) * amp
        for i, f in enumerate((880, 1320, 1760)):
            b = int(0.05 * i * SR); seg[b:] += np.sin(2 * np.pi * f * d[:len(d) - b]) * np.exp(-d[:len(d) - b] * 2.5) * 0.12
        e = min(n, a + len(seg)); y[a:e] += seg[:e - a]
    for sec, key in cfg["whoosh"]:
        s0 = find(sec, key)
        if s0 is not None: whoosh(max(0, s0 - 0.3))
    e = find(cfg["hit"][0], cfg["hit"][1], True)
    if e is not None: hit(e - 0.1)
    y /= max(1e-9, np.max(np.abs(y))); y *= 0.6; st = np.stack([y, y], 1)
    with wave.open(out, "wb") as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((st * 32767).astype("<i2").tobytes())
if __name__ == "__main__": main(*sys.argv[1:4])
