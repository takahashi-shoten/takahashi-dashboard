"""Self-made ambient BGM (no third-party rights). Usage: bgm_ambient.py OUT.wav TOTAL_SEC CLIMB_START_SEC CLIMB_END_SEC
84 bpm; soft additive pads (Am-F-C-G-ish, open voicings), sub bass, sparse plucked arp from 15%, riser into the ascent, release + fade. Plain numpy."""
import sys, wave
import numpy as np
SR = 44100
def midi(n): return 440.0 * 2 ** ((n - 69) / 12)
def ma(x, k): c = np.cumsum(np.insert(x, 0, 0.0)); return (c[k:] - c[:-k]) / k
def main(out, T, c0, c1):
    T, c0, c1 = float(T), float(c0), float(c1); n = int(T * SR); t = np.arange(n) / SR; rng = np.random.default_rng(5)
    inten = np.where(t < c0, 0.25 + 0.55 * (t / c0) ** 1.5, np.where(t < c1, 0.8 + 0.2 * (t - c0) / max(1, c1 - c0), 0.45 + 0.55 * np.exp(-(t - c1) / 8.0)))
    inten *= np.clip(t / 3.0, 0, 1) * np.clip((T - t) / 10.0, 0, 1)
    beat = 60 / 84; CH = beat * 8
    prog = [[57, 64, 69, 72], [53, 60, 65, 69], [48, 55, 64, 67], [55, 59, 62, 67]]
    pad = np.zeros(n); sub = np.zeros(n); arp = np.zeros(n)
    for i in range(int(np.ceil(T / CH))):
        a, b = int(i * CH * SR), min(n, int((i + 1) * CH * SR)); tt = t[a:b]; ch = prog[i % 4]; w = np.clip(np.minimum(tt - tt[0], tt[-1] - tt) / 2.0, 0, 1) ** 1.2
        for nn in ch:
            f = midi(nn); pad[a:b] += (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(2 * np.pi * 2 * f * tt + 1) + 0.15 * np.sin(2 * np.pi * 3 * f * tt)) * w
        sub[a:b] += np.sin(2 * np.pi * midi(ch[0] - 12) * tt) * w
        if t[a] > T * 0.15:
            for k in range(16):
                s = a + int(k * CH / 16 * SR)
                if k % 2 == 1 and t[a] < c0 * 0.5: continue
                m = min(b, s + int(0.8 * SR))
                if s >= b: break
                d = np.arange(m - s) / SR; arp[s:m] += np.sin(2 * np.pi * midi(ch[(k * 3) % 4] + 12) * d) * np.exp(-d * 5.0) * 0.5
    riser = np.pad(ma(rng.standard_normal(n), 12), (0, 11)) * (np.clip((t - (c0 - 14)) / 14, 0, 1) ** 2) * (t < c1 + 1) * 1.2
    mix = (pad * 0.10 + sub * 0.18) * inten + arp * 0.10 * inten ** 1.5 + riser * 0.35
    mix /= np.max(np.abs(mix)) + 1e-9; mix *= 0.8
    st = np.stack([mix, np.roll(mix, int(0.012 * SR))], 1)
    with wave.open(out, "wb") as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((st * 32767).astype("<i2").tobytes())
if __name__ == "__main__": main(*sys.argv[1:5])
