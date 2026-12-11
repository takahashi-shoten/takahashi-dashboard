"""Self-made BGM (no third-party rights): slow classical-style build-up synthesized with numpy. Usage: bgm_synth.py OUT.wav TOTAL_SEC CLIMAX_SEC [seed]
Structure: sparse pad -> adds bass/strings -> arpeggio + timpani swell -> climax (full chord, cymbal-like noise swell) -> resolution + fade."""
import sys, wave
import numpy as np
SR = 44100
def midi(n): return 440.0 * 2 ** ((n - 69) / 12)
def env_curve(t, T, Tc):
    """0..1 intensity: slow rise to 1.0 at Tc, then release to ~0.35 and fade out over the last 12 s."""
    x = np.where(t < Tc, 0.12 + 0.88 * (t / Tc) ** 1.8, 0.35 + 0.65 * np.exp(-(t - Tc) / 9.0))
    fade = np.clip((T - t) / 12.0, 0, 1)
    return x * fade
def saw_pad(freq, t, det=0.003, voices=5):
    out = np.zeros_like(t)
    for k in range(voices):
        f = freq * (1 + det * (k - voices // 2)); ph = (t * f) % 1.0
        out += 2 * ph - 1
    return out / voices
def lowpass(x, cutoff, sr=SR):
    a = np.exp(-2 * np.pi * cutoff / sr); y = np.zeros_like(x); s = 0.0
    # vectorised one-pole via lfilter-free cumulative trick (block loop is fine for minutes of audio)
    for i in range(0, len(x), 1):
        s = a * s + (1 - a) * x[i]; y[i] = s
    return y
def main(out, T, Tc, seed=7):
    rng = np.random.default_rng(seed); n = int(T * SR); t = np.arange(n) / SR; inten = env_curve(t, T, Tc)
    # progression (D minor -> relative major build -> D major at climax), each chord 8 s; chords as MIDI note sets
    prog = [[50, 57, 62, 65], [46, 53, 58, 62], [53, 57, 60, 65], [48, 55, 60, 64], [50, 57, 62, 65], [46, 53, 58, 62], [55, 59, 62, 67], [50, 57, 62, 66]]
    CH = 8.0; pad = np.zeros(n); bass = np.zeros(n); arp = np.zeros(n)
    for i in range(int(np.ceil(T / CH))):
        a, b = int(i * CH * SR), min(n, int((i + 1) * CH * SR)); tt = t[a:b]
        chord = prog[i % len(prog)] if (i * CH) < Tc - CH else ([50, 57, 62, 66] if i * CH < Tc + CH else [50, 57, 62, 66])  # D major at/after climax
        loc = np.clip(np.minimum(tt - tt[0], tt[-1] - tt) / 1.5, 0, 1)   # crossfade each chord
        for nn in chord: pad[a:b] += saw_pad(midi(nn), tt) * loc
        bass[a:b] += np.sin(2 * np.pi * midi(chord[0] - 12) * tt) * loc
        if tt[0] > T * 0.25:
            for k in range(16):   # 8th-note arpeggio, gentle plucks
                s = int(k * CH / 16 * SR)
                if a + s >= b: break
                m = min(b, a + s + int(0.9 * SR)); d = np.arange(m - (a + s)) / SR
                arp[a + s:m] += np.sin(2 * np.pi * midi(chord[k % 4] + 12) * d) * np.exp(-d * 3.0) * 0.5
    pad = lowpass(pad, 900 + 2600 * 0.5); pad /= np.max(np.abs(pad)) + 1e-9; bass /= np.max(np.abs(bass)) + 1e-9; arp /= np.max(np.abs(arp)) + 1e-9
    # timpani-like swell before climax and a hit at the climax; cymbal-like noise swell
    timp = np.zeros(n)
    for hit_t, amp in [(Tc - 12 + k * 1.5, 0.3 + 0.7 * k / 8) for k in range(8)] + [(Tc, 1.0)]:
        s = int(hit_t * SR)
        if 0 <= s < n:
            m = min(n, s + SR * 2); d = np.arange(m - s) / SR; timp[s:m] += amp * np.sin(2 * np.pi * (70 - 25 * d) * d) * np.exp(-d * 3.5)
    noise = rng.standard_normal(n); sw = np.clip((t - (Tc - 6)) / 6, 0, 1) * np.exp(-np.clip(t - Tc, 0, None) / 3.0); cym = lowpass(noise, 6000) * sw
    cym /= np.max(np.abs(cym)) + 1e-9
    mix = pad * (0.35 + 0.65 * inten) * 0.55 + bass * (0.2 + 0.5 * inten) * 0.35 + arp * np.clip(inten - 0.25, 0, 1) * 0.45 + timp * 0.5 + cym * 0.18
    mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.7
    st = np.stack([mix, np.roll(mix, int(0.012 * SR))], 1)   # tiny Haas delay for width
    with wave.open(out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype("<i2").tobytes())
    # loudness curve (RMS dBFS per 10 s) for the plan
    seg = int(10 * SR); print("RMS dBFS per 10s:", [round(20 * np.log10(np.sqrt(np.mean(mix[i:i + seg] ** 2)) + 1e-9), 1) for i in range(0, n, seg)])
if __name__ == "__main__": main(sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 7)
