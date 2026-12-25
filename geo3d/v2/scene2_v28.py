"""G1 v2.8 = v2.7 + (1) 0 m sea-level translucent plane + vertical depth ticks (fades away to reveal the trench as a valley), (2) profile chart moved to top right, (3) DEM interpolation/smoothing, anti-aliased contours, soft near-field splats.
Previous doc: G1 v2.7 (owner: start in 3D from the first second; the line must be one continuous glowing path). Derived from v2.6 (storyboard + no-reuse generator). 2D-map board/reveal code is kept but unused.
Previous doc: G1 v2.6: storyboarded renderer. First part (before 'データを3Dで見てみましょう') = distinct 2D map pictures (>=4.4 s each, no re-use), then a one-cut 2D->3D reveal
(vertical exaggeration 0 -> 1.0 rising, hillshade fading in, camera swinging from top-down to oblique), then 1.0 -> 1.8x, then 3D cuts that never repeat a (setup, variant, style).
Usage: scene2_v26.py chunk|frame TIMING SCRIPT ...   (same as scene2.py) ; scene2_v26.py board TIMING OUT.md  writes the storyboard + reuse self-check."""
import json, math, os, subprocess, sys, time
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene2 as m
W, H, S = m.W, m.H, m.S
FUJI, DEEP_LL = m.FUJI, (34.5507, 138.6083)
def gauss1d(a, sig, axis):
    r = int(3 * sig + 1); k = np.exp(-0.5 * (np.arange(-r, r + 1) / sig) ** 2); k /= k.sum(); pad = [(0, 0)] * a.ndim; pad[axis] = (r, r); ap = np.pad(a, pad, mode="edge")
    out = np.zeros_like(a)
    for i, kv in enumerate(k): out += kv * np.take(ap, np.arange(i, i + a.shape[axis]), axis=axis)
    return out
def gauss2(a, sig): return gauss1d(gauss1d(a, sig, 0), sig, 1)
def smooth_dem(h, s_land=1.5, s_sea=4.0):
    """v2.8: the z11 Terrarium heights are integer metres on a ~62 m grid (terraces). Light Gaussian on land (rounds the stair-steps, keeps ridges), stronger on the sea floor (ETOPO1 source is ~1.8 km).
    Blend by a smoothed land mask so the coast line stays put."""
    hl = gauss2(h, s_land); hs = gauss2(h, s_sea); k = np.clip(gauss2((h > 0).astype(np.float64), 2.0), 0, 1); out = hl * k + hs * (1 - k)
    return np.where(h > 0.5, np.maximum(out, 0.6), np.minimum(out, -0.6))
class World3(m.World):
    def __init__(self):
        super().__init__(); w0 = (self.wflat.reshape(self.hraw.shape)); h = smooth_dem(self.hraw); self.hraw = h; self.h = h * w0
        self.col = (m.colour(h) * (0.45 + 0.75 * m.shade(h))[..., None])
        gy, gx = np.gradient(h, m.MPP); gm = np.hypot(gx, gy); sh = m.shade(h); hyp = m.colour(h).astype(np.float32)
        self.col_shaded = self.col.astype(np.float32); self.col_hypso = np.clip(hyp * 0.92 + 28, 0, 255).astype(np.float32)
        self.col_hill = (np.clip(30 + 215 * sh, 0, 255)[..., None] * np.ones(3)).astype(np.float32)
        sl = np.degrees(np.arctan(gm)); R = [(0, (40, 110, 170)), (4, (110, 185, 130)), (12, (240, 225, 100)), (25, (235, 130, 55)), (40, (185, 40, 40))]
        xs = [r[0] for r in R]; self.col_slope = (np.stack([np.interp(sl, xs, [r[1][c] for r in R]) for c in range(3)], -1) * (0.75 + 0.25 * sh)[..., None]).astype(np.float32)
        # anti-aliased contour lines: distance to the nearest contour level measured in grid pixels (gradient-normalised), soft 1.2 px lines (v2.7 used a hard threshold -> thick jagged lines on steep land)
        gp = np.maximum(gm * m.MPP, 0.35)
        def cline(iv): return np.clip(1.5 - np.abs(h - np.round(h / iv) * iv) / gp, 0, 1) * np.clip((iv / gp - 2.5) / 4.0, 0, 1) * (np.abs(h) > 3)   # fade lines where they would be < 2.5 px apart
        d1 = cline(250.0); d4 = cline(1000.0)
        c = self.col_hypso * (0.85 + 0.15 * sh)[..., None]; c = c * (1 - 0.45 * d1[..., None]); c = c * (1 - 0.75 * d4[..., None]); self.col_contour = c.astype(np.float32)
        sea = (h < 0)[..., None]; self.col_bath = np.where(sea, self.col_hypso, (175 * (0.65 + 0.35 * sh))[..., None] * np.ones(3)).astype(np.float32)
        self.col_land = np.where(sea, np.array([128, 134, 142], np.float32), self.col_hypso * (0.8 + 0.2 * sh)[..., None]).astype(np.float32)
        a, b = [int(round(v)) for v in m.ll_px(35.15, 138.15)][::-1], [int(round(v)) for v in m.ll_px(34.55, 138.75)][::-1]
        sub = h[a[0]:b[0], a[1]:b[1]]; iy, ix = np.unravel_index(np.argmin(sub), sub.shape); self.deep_px = (a[1] + ix, a[0] + iy); self.deep = m.px_ll(*self.deep_px); self.deep_h = float(sub.min())
        fy, fx = [int(round(v)) for v in m.ll_px(*FUJI)][::-1]; self.fuji_h = float(h[fy - 8:fy + 9, fx - 8:fx + 9].max())
m.World = World3
m.SPLAT_SOFT = True; m.PROF_BOX = (1330, 110, 540, 160)
m.VARIANTS = list(m.VARIANTS) + [(15, 1.25), (-15, 0.7), (55, 0.9), (-55, 1.1)]   # 9 camera variants x 8 set-ups = 72 distinct 3D pictures (>= the ~50 3D cuts)
LINE_LOG = []
CUR_T = 0.0
_hcache = {}
def smooth_heights(w, pts, win=15):
    k = id(pts)
    if k not in _hcache:
        h = np.array([w.hat(*q) for q in pts]); pad = np.pad(h, (win // 2, win // 2), mode="edge"); _hcache[k] = np.convolve(pad, np.ones(win) / win, mode="valid")
    return _hcache[k]
def draw_line(sc, d, cam, f, r, up, foc, zb, pts, prog, width=1.0, color=(255, 214, 90)):
    """One continuous glowing path: every point is projected (no occlusion/off-screen drop-outs; only points behind the camera split the path), lifted above the smoothed terrain,
    drawn as a single polyline per layer (constant glow), with a bright head while it advances. Logs run/visibility counts for the frame check."""
    if color == (90, 230, 255) and sc.a0 - 0.3 <= CUR_T < sc.a1: return []   # while the single 90 km path is shown, the trough axis is hidden (one line, not two)
    n = max(2, int(len(pts) * prog)); hs = smooth_heights(sc.w, pts); runs = []; cur = []
    for (lat, lon), hh in zip(pts[:n], hs[:n]):
        q = m.project(sc.w, cam, f, r, up, foc, lat, lon, hh + 350)
        if q is None:
            if len(cur) > 1: runs.append(cur)
            cur = []
        else: cur.append((float(np.clip(q[0], -20000, 20000)), float(np.clip(q[1], -20000, 20000))))
    if len(cur) > 1: runs.append(cur)
    for wd, al in ((int(18 * S * width), 40), (int(10 * S * width), 95), (max(3, int(5 * S * width)), 255)):
        for run in runs: d.line(run, fill=color + (al,), width=wd, joint="curve")
    if runs and prog < 0.999:
        x, y = runs[-1][-1]; rr = 12 * S * width; d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 255, 255, 255))
    LINE_LOG.append({"runs": len(runs), "n": n, "total": len(pts), "color": color, "runs_xy": runs})
    return runs
m.draw_line = draw_line
def sm(x): return x * x * (3 - 2 * x)
def ease(x): return float(np.clip(x, 0, 1))
def starts(timing):
    d = {}
    for sec in timing["sections"]:
        for s in sec["sentences"]: d[s["text"]] = s["start"]
    return d
def at(timing, key, off=0.0):
    for sec in timing["sections"]:
        for s in sec["sentences"]:
            if key in s["text"]: return s["start"] + off
    raise KeyError(key)
def top_cam(w, lat, lon, width_km, dlat=0.0, dlon=0.0):
    alt = width_km * 965.0; x, y = m.ll_xy(lat + dlat, lon + dlon, w.hh, w.ww); tgt = np.array([x, y, 0.0]); cam = np.array([x, y - 120.0, alt]); return (cam,) + m.basis(cam, tgt)
# ---- 2D storyboard: (key sentence, offset, style, center lat/lon, width km start -> end, pan (dlat, dlon), overlay)
def board(timing):
    T = lambda k, o=0.0: at(timing, k, o)
    C = [
     ("A", 0.0, "hypso", (35.02, 138.64), (96, 86), (0, 0), "both_small"),
     ("B", T("なぜこれらは"), "hill", (34.95, 138.66), (92, 80), (0, 0), "link"),
     ("C", T("富士山が標高3,776メートル", 1.1), "contour", (35.30, 138.73), (46, 32), (0, 0), "fuji"),
     ("D", T("その南に広がる駿河湾"), "bath", (34.78, 138.62), (70, 56), (0, 0), "bay"),
     ("E", T("最深部で水深"), "contour", (34.58, 138.62), (62, 48), (0, 0), "deep"),
     ("F", T("しかし、これら二つ", 1.0), "slope", (35.00, 138.64), (98, 88), (0, 0), "both_small"),
     ("G", T("陸と海を合わせると"), "chart", None, None, None, "chart"),
     ("H", T("多くの人は"), "land", (35.10, 138.62), (96, 86), (-0.08, 0.0), "none"),
     ("I", T("しかし、この巨大な"), "hill", (35.30, 138.62), (60, 46), (0, 0.06), "fuji"),
     ("J", T("地球のダイナミック"), "contour", (34.85, 138.64), (98, 90), (0.14, 0), "none"),
     ("K", T("陸上の標高と海底"), "merge", (34.95, 138.64), (96, 92), (0, 0), "none"),
     ("L", T("日常の風景"), "hypso", (34.95, 138.64), (94, 90), (0, 0), "both_small"),
    ]
    return C
m.SETUPS["line_a"] = ((34.20, 138.02, 34000, 34.98, 138.66, 0), (34.28, 138.18, 30000, 34.98, 138.66, 0))     # whole deepest-point -> summit path in view (SW oblique)
m.SETUPS["line_b"] = ((34.45, 139.30, 36000, 34.95, 138.66, 0), (34.35, 139.15, 32000, 34.95, 138.66, 0))      # same path from the SE
class Scene3(m.Scene):
    def __init__(self, timing, script):
        super().__init__(timing, script); w = self.w
        self.t_exag = at(timing, "高低差を明確にするため"); self.t_exag_end = at(timing, "富士山の山頂から南へ"); self.t_rev = self.t_exag - 1e9   # no 2D intro / reveal in v2.7
        self.p_on = timing["sections"][2]["start"]; self.p_fade = at(timing, "最深部は"); self.p_off = self.p_fade + 3.5; self.t_tick = at(timing, "駿河湾の海底に向かって")
        self.a0 = at(timing, "直線距離"); self.a1 = at(timing, "静岡県の公式資料")
        # smooth the data-derived trough axis (raw per-latitude minima zig-zag) so the glowing line is one clean curve
        lat = np.array([q[0] for q in self.trough]); lon = np.array([q[1] for q in self.trough]); pad = np.pad(lon, (3, 3), mode="edge"); lon = np.convolve(pad, np.ones(7) / 7, mode="valid"); self.trough = list(zip(lat, lon))
        self.segs = self.cuts(timing); self.col_cache = {}
    def cuts(self, timing):
        """All 3D from the first second: >= 4.5 s per cut, no (set-up, variant) re-use, style/exaggeration varied per cut; fixed line-view cuts while the 90 km line is drawn."""
        rng = np.random.default_rng(27); out = []; used = set(); used_style = set()
        pats = {0: [5.0, 5.0], 1: [5.0, 5.4, 4.8, 5.2], 2: [4.8, 4.6, 5.0], 3: [4.6, 4.8, 4.6, 5.0], 4: [4.8, 5.0], 6: [4.8, 5.2, 4.8]}
        styles = ["shaded", "contour", "shaded", "slope", "hill", "shaded", "bath", "shaded", "land", "contour"]; exags = [1.8, 1.4, 1.0, 1.8, 1.2, 1.6, 1.8, 1.0, 1.4, 1.8]
        K = 0
        for si, sec in enumerate(timing["sections"]):
            t0, t1 = sec["start"], sec["start"] + sec["duration"]
            if si == 5: out.append(dict(t0=t0, t1=t1, sec=5, setup="climax", style="shaded", var=(0, 1.0), exag=1.8)); continue
            t = t0; k = 0; sts = [x["start"] for x in sec["sentences"]]
            while t < t1 - 0.4:
                if si == 2 and abs(t - self.a0) < 0.05:   # fixed line-view cuts: the path is drawn from the deepest point to the summit, then stays lit
                    mid = self.a0 + 6.5; out.append(dict(t0=t, t1=mid, sec=si, setup="line_a", var=(0, 1.0), style="shaded", exag=1.8)); out.append(dict(t0=mid, t1=self.a1, sec=si, setup="line_b", var=(0, 1.0), style="shaded", exag=1.8)); t = self.a1; continue
                te = t + pats[si][k % len(pats[si])] * float(rng.uniform(0.97, 1.06)); near = [x for x in sts if abs(x - te) < 0.8 and x > t + 4.5]
                if near: te = near[0]
                if si == 2 and t < self.a0 < te + 4.5: te = self.a0 if self.a0 - t >= 4.5 else self.a0
                if t1 - te < 4.5: te = t1
                te = min(te, t1); stl = styles[K % len(styles)]; ex = exags[K % len(exags)]
                rise = (t <= self.t_exag < te)
                if rise: ex = 1.0
                elif t >= self.t_exag or si > 2: ex = 1.8
                pool = list(m.ORDER[si]) + [x for x in m.SETUPS if x not in m.ORDER[si] and not x.startswith("line_")]
                cand = [(n, v) for n in pool for v in m.VARIANTS if (n, v) not in used and (n, stl) not in used_style] or [(n, v) for n in pool for v in m.VARIANTS if (n, v) not in used] or [(n, v) for n in pool for v in m.VARIANTS]
                n, v = cand[0]; used.add((n, v)); used_style.add((n, stl)); sg = dict(t0=t, t1=te, sec=si, setup=n, var=v, style=stl, exag=ex)
                if rise: sg["rise"] = True
                out.append(sg); t = te; k += 1; K += 1
        return out
    def colour_for(self, style):
        w = self.w; return {"shaded": w.col_shaded, "hypso": w.col_hypso, "hill": w.col_hill, "slope": w.col_slope, "contour": w.col_contour, "bath": w.col_bath, "land": w.col_land}[style]
    def exag_at(self, t):
        sg = self.seg_at(t)
        if sg.get("rise"): return 1.0 + 0.8 * sm(ease((t - self.t_exag - 0.5) / 3.2))
        return sg.get("exag", 1.8)
    def cam2d(self, seg, t):
        u = ease((t - seg["t0"]) / max(0.5, seg["t1"] - seg["t0"])); wd = seg["wd"][0] + (seg["wd"][1] - seg["wd"][0]) * sm(u); la, lo = seg["center"]
        return top_cam(self.w, la, lo, wd, seg["pan"][0] * u, seg["pan"][1] * u)
    def camera(self, t):
        s = self.seg_at(t)
        if s["setup"] == "2d": return self.cam2d(s, t), None
        if s["setup"] == "reveal":
            w = self.w; u = ease((t - self.t_rev) / 6.0); k = sm(u)
            a = self.cam2d([x for x in self.segs if x.get("name") == "L"][0], self.t_rev)   # start = framing of cut L
            cam0, tg0 = a[0], np.array(m.ll_xy(34.95, 138.64, w.hh, w.ww) + (0.0,))
            c1 = np.array(list(m.ll_xy(34.30, 138.70, w.hh, w.ww)) + [16000.0]); t1 = np.array(list(m.ll_xy(35.20, 138.73, w.hh, w.ww)) + [1200.0])
            cam = cam0 * (1 - k) + c1 * k; tgt = tg0 * (1 - k) + t1 * k; cam = cam + np.array([0, -150.0 * (1 - k), 0]); return (cam,) + m.basis(cam, tgt), None
        if s["setup"] == "chart": return None, None
        return super().camera(t)
def chart_frame(sc, t, seg):
    im = Image.new("RGB", (W, H)); g = np.linspace(0, 1, H)[:, None, None]; arr = (np.array([14, 24, 44]) * (1 - g) + np.array([30, 52, 84]) * g) * np.ones((1, W, 1)); im = Image.fromarray(arr.astype(np.uint8)); d = ImageDraw.Draw(im)
    u = sm(ease((t - seg["t0"]) / 1.4)); ppm = 0.108 * S; y0 = int(H * 0.56); cx = W * 0.5; bw = 190 * S; f1 = m.ImageFont.truetype(m.FONT, int(54 * S)); f2 = m.ImageFont.truetype(m.FONT, int(40 * S)); f3 = m.ImageFont.truetype(m.FONT, int(84 * S))
    d.line([(W * 0.18, y0), (W * 0.82, y0)], fill=(230, 240, 255), width=max(2, int(4 * S))); d.text((W * 0.19, y0 - 54 * S), "海面 0m", font=f2, fill=(230, 240, 255))
    h1 = 3776 * ppm * u; h2 = 2500 * ppm * u
    d.rectangle([cx - 340 * S - bw / 2, y0 - h1, cx - 340 * S + bw / 2, y0], fill=(240, 170, 60)); d.rectangle([cx - 340 * S - bw / 2, y0, cx - 340 * S + bw / 2, y0 + h2], fill=(60, 140, 220))
    d.text((cx - 340 * S - 110 * S, y0 - h1 - 66 * S), "富士山 3,776m", font=f1, fill=(255, 235, 150), stroke_width=3, stroke_fill=(0, 0, 0)); d.text((cx - 340 * S - 150 * S, y0 + h2 + 12 * S), "駿河湾 最深約2,500m", font=f2, fill=(190, 225, 255), stroke_width=3, stroke_fill=(0, 0, 0))
    b = sm(ease((t - seg["t0"] - 1.6) / 0.9))
    if b > 0:
        xb = cx + 40 * S; yt = y0 - 3776 * ppm; yb = y0 + 2500 * ppm; col = (255, 255, 255)
        d.line([(xb, yt), (xb + 40 * S, yt), (xb + 40 * S, yb), (xb, yb)], fill=col, width=max(3, int(6 * S)))
        d.text((xb + 70 * S, (yt + yb) / 2 - 80 * S), "約6,000m以上", font=f3, fill=(255, 235, 120, int(255 * b)), stroke_width=4, stroke_fill=(0, 0, 0)); d.text((xb + 70 * S, (yt + yb) / 2 + 20 * S), "の高低差", font=f1, fill=(255, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0))
    return np.asarray(im)
def labels2d(sc, d, cam, f, r, up, foc, ov, small=False):
    w = sc.w
    def lab(lat, lon, text, sub=""):
        q = m.project(w, cam, f, r, up, foc, lat, lon, 0.0)
        if q and 30 < q[0] < W - 420 * S and 30 < q[1] < H - 120 * S:
            d.ellipse([q[0] - 9 * S, q[1] - 9 * S, q[0] + 9 * S, q[1] + 9 * S], fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=2); d.text((q[0] + 18 * S, q[1] - 28 * S), text, font=sc.f_l, fill=(255, 255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
            if sub: d.text((q[0] + 18 * S, q[1] + 22 * S), sub, font=sc.f_s, fill=(255, 235, 150, 255), stroke_width=3, stroke_fill=(0, 0, 0, 255))
    if ov in ("both", "both_small", "link", "fuji", "reveal"): lab(*FUJI, "富士山", "標高 3,776m")
    if ov in ("both", "both_small", "link", "deep", "bay", "reveal"): lab(*DEEP_LL, "駿河湾の最深部", "水深 約2,500m")
def plane_mask(sc, cam, f, r, up, foc, zb):
    """pixels whose view ray hits the 0 m plane in front of the terrain (= seen through the water) and the shoreline band (plane meets terrain)."""
    ys, xs = np.mgrid[0:H, 0:W]; xn = (xs - W / 2) / foc; yn = -(ys - H / 2) / foc; dz = f[2] + xn * r[2] + yn * up[2]
    ok = dz < -1e-6; tt = np.where(ok, -cam[2] / np.where(ok, dz, -1), 0)
    px = cam[0] + tt * (f[0] + xn * r[0] + yn * up[0]); py = cam[1] + tt * (f[1] + xn * r[1] + yn * up[1])
    hw, hh_ = sc.w.ww / 2 * m.MPP, sc.w.hh / 2 * m.MPP; e = np.clip((1 - np.maximum(np.abs(px) / hw, np.abs(py) / hh_) - 0.08) / 0.06, 0, 1); inside = ok & (tt > 300)   # fade out toward the map border (same place where terrain fades into the sky)
    return (inside & (tt < zb)) * e, (inside & (np.abs(zb - tt) < 0.0012 * tt)) * e
def plane_alpha(sc, t):
    """sea-level plane visibility: in during the first second of section 2, holds, then fades out over the 'deepest point' sentence so the trench appears as a valley."""
    if not (sc.p_on <= t < sc.p_off + 0.05): return 0.0
    return ease((t - sc.p_on) / 1.0) * (1 - sm(ease((t - sc.p_fade) / (sc.p_off - sc.p_fade))))
def tick_layer(sc, d, cam, f, r, up, foc, t, a):
    """vertical depth gauge at the deepest point: line from the 0 m surface down to the sea floor with ticks every 500 m (labels: depth, official value at the bottom)."""
    w = sc.w; lat, lon = w.deep; base = -w.deep_h
    def P(hgt):
        q = m.project(w, cam, f, r, up, foc, lat, lon, hgt); return None if q is None else (q[0], q[1])
    top, bot = P(0.0), P(w.deep_h)
    if top is None or bot is None: return
    A = int(255 * a)
    for wd, al in ((int(10 * S), 60), (max(2, int(3 * S)), 255)): d.line([top, bot], fill=(255, 255, 255, int(al * a)), width=wd)
    last = -1e9
    for k in range(0, 6):
        hg = -500.0 * k; q = P(hg)
        if q is None: continue
        d.line([(q[0] - 14 * S, q[1]), (q[0] + 14 * S, q[1])], fill=(255, 255, 255, A), width=max(2, int(3 * S)))
        if q[1] - last < 17 * S and k not in (0, 5): continue
        last = q[1]; d.text((q[0] + 22 * S, q[1] - 16 * S), "水面 0m" if k == 0 else f"{hg:,.0f}m".replace("-", "−"), font=sc.f_xs, fill=(255, 245, 190, A), stroke_width=2, stroke_fill=(0, 0, 0, A))
    d.text((bot[0] + 22 * S, bot[1] + 2 * S), "最深部 約−2,500m(公式値)", font=sc.f_xs, fill=(255, 235, 120, A), stroke_width=3, stroke_fill=(0, 0, 0, A))
def render_frame(sc, t):
    global CUR_T; CUR_T = t
    seg = sc.seg_at(t); w = sc.w
    m.EXAG = sc.exag_at(t); sty = seg.get("style", "shaded")
    if seg["setup"] in ("2d", "reveal"):
        if seg["setup"] == "2d" and sty == "merge":
            u = ease((t - seg["t0"]) / (seg["t1"] - seg["t0"])); a, b, c = w.col_land, w.col_bath, w.col_hypso
            col = a * (1 - sm(ease(u * 3))) + b * sm(ease(u * 3)) if u < 0.5 else b * (1 - sm(ease((u - 0.45) * 3))) + c * sm(ease((u - 0.45) * 3))
        elif seg["setup"] == "reveal":
            k = sm(ease((t - sc.t_rev - 0.1) / 2.6)); col = w.col_hypso * (1 - k) + w.col_shaded * k
        else: col = sc.colour_for(sty)
        c = sc.camera(t); cam, f, r, up = c[0]; img, z, foc = m.render_points(w, col, cam, f, r, up)
        im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA"); lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        ov = seg.get("ov", "reveal"); labels2d(sc, d, cam, f, r, up, foc, ov)
        if ov == "link":   # glowing link line between the summit and the deepest point (data points)
            pts = w.line(DEEP_LL, FUJI, n=120); m.draw_line(sc, d, cam, f, r, up, foc, z, pts, ease((t - seg["t0"]) / 2.5), 1.2, (255, 214, 90))
        if t < 6.5: d.text((60 * S, 50 * S), "富士山と駿河湾 ― 約6,000mの落差", font=m.ImageFont.truetype(m.FONT, int(54 * S)), fill=(255, 255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
        cap = {"hypso": "標高の色分け図", "hill": "陰影起伏図", "contour": "等高線(250mごと)", "bath": "海底の深さ(陸は灰色)", "slope": "傾斜の強さ(赤=急)", "land": "陸の標高(海は灰色)", "merge": "陸の標高+海底の深さを統合"}.get(sty)
        if cap and seg["setup"] == "2d": d.text((60 * S, 130 * S), cap, font=sc.f_s, fill=(255, 255, 255, 235), stroke_width=3, stroke_fill=(0, 0, 0, 220))
        return np.asarray(Image.alpha_composite(im, lay).convert("RGB"))
    # 3D cuts: style colour + original overlays
    col = sc.colour_for(sty); c = sc.camera(t); (cam, f, r, up), p = (c[0][0], c[0][1], c[0][2], c[0][3]), c[1]
    img, z, foc = m.render_points(w, col, cam, f, r, up); pa = plane_alpha(sc, t) if seg["setup"] != "climax" else 0.0
    if pa > 0:   # translucent 0 m water surface: everything seen through it is tinted; the shoreline band is drawn as a bright line
        under, line = plane_mask(sc, cam, f, r, up, foc, z); tint = np.array([95, 200, 255.0])
        ku = (0.30 * pa * under)[..., None]; img = img * (1 - ku) + tint * ku; kl = (0.75 * pa * line)[..., None]; img = img * (1 - kl) + np.array([215, 248, 255.0]) * kl
    out = m.overlays(sc, img, z, t, seg, cam, f, r, up, foc, p)
    if seg["setup"] != "climax" and (pa > 0 or sc.t_tick <= t < sc.a0):
        ta = ease((t - sc.t_tick) / 1.0) * (1 - ease((t - (sc.a0 - 1.0)) / 1.0)) if t >= sc.t_tick else 0.0
        im = Image.fromarray(out).convert("RGBA"); lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        if ta > 0: tick_layer(sc, d, cam, f, r, up, foc, t, ta)
        if pa > 0.02: d.rectangle([60 * S, 190 * S, 400 * S, 248 * S], fill=(0, 0, 0, int(120 * pa))); d.text((74 * S, 196 * S), "水面 = 0m の基準面", font=sc.f_s, fill=(190, 235, 255, int(255 * pa)), stroke_width=2, stroke_fill=(0, 0, 0, int(255 * pa)))
        out = np.asarray(Image.alpha_composite(im, lay).convert("RGB"))
    if seg["setup"] != "climax":   # always show the vertical exaggeration actually used in this cut
        im = Image.fromarray(out).convert("RGBA"); lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); d.rectangle([60 * S, 120 * S, 400 * S, 178 * S], fill=(0, 0, 0, 120))
        d.text((74 * S, 126 * S), f"縦方向 ×{m.EXAG:.1f}", font=sc.f_s, fill=(255, 235, 120, 255), stroke_width=2, stroke_fill=(0, 0, 0, 255)); out = np.asarray(Image.alpha_composite(im, lay).convert("RGB"))
    return out
def storyboard(sc, out):
    rows = ["# G1 v2.7 絵コンテ(自動生成)と使い回し自己点検", "| # | 開始(秒) | 長さ | 種類 | 絵(地図/アングル/表示) | 備考 |", "|---|---|---|---|---|---|"]; seen = {}; dup = []
    for i, s in enumerate(sc.segs):
        key = (s["setup"], s.get("name"), s.get("style"), tuple(s.get("center") or ()), tuple(s.get("var") or ()))
        pic = f"{s['setup']} / {s.get('name', '')} / 表示={s.get('style')} / 変種={s.get('var')}" + (f" / 中心={s.get('center')} 幅{s['wd'][0]}→{s['wd'][1]}km" if s.get("center") else "")
        k2 = (s["setup"], s.get("style"), s.get("center"), s.get("var")) if s["setup"] != "climax" else None
        if k2 and k2 in seen: dup.append((i, seen[k2]))
        if k2: seen[k2] = i
        rows.append(f"| {i} | {s['t0']:.1f} | {s['t1'] - s['t0']:.1f} | {'2D地図' if s['setup'] == '2d' else ('グラフ' if s['setup'] == 'chart' else ('2D→3D' if s['setup'] == 'reveal' else ('山場' if s['setup'] == 'climax' else '3D')))} | {pic} | |")
    d2 = [x["t1"] - x["t0"] for x in sc.segs if x["setup"] != "climax"]; rows += ["", f"- 使い回し点検: 同一(種類,表示,中心,変種)の再登場 = **{len(dup)}件** {dup}", f"- 山場を除くカット数 {len(d2)}、最短 {min(d2):.1f}秒、平均 {sum(d2) / len(d2):.1f}秒", f"- 全編3D(冒頭から)。縦方向は場面により1.0〜1.8倍(画面左上に表示)、『縦方向を約1.8倍に強調』({sc.t_exag:.1f}秒)で1.0→1.8倍、以降1.8倍固定", f"- 90kmの線: {sc.a0:.1f}秒から最深点→山頂へ連続して走り、以降もセクション終わりまで点灯(固定の2カットで全体を表示: {sc.a0:.1f}〜{sc.a1:.1f}秒)"]
    open(out, "w", encoding="utf-8").write("\n".join(rows) + "\n"); return dup
def linecheck(sc, t0, t1, step=0.5):
    """Frame-level automatic check of the 90 km path in the window: (1) exactly ONE continuous run (no gap: every point projected, none dropped), (2) the head advances monotonically while drawing and the whole path
    stays lit afterwards (n == total once complete), (3) constant glow (alpha/colour are constants by construction; checked as the set of drawn colours), (4) during the fixed line-view cuts a large part of the path is on screen."""
    bad = []; prev_n = 0; cols = set()
    for k in range(int((t1 - t0) / step) + 1):
        t = t0 + k * step; LINE_LOG.clear(); render_frame(sc, t); ys = [e for e in LINE_LOG if e["color"] == (255, 214, 90)]
        if not ys: bad.append((round(t, 1), "no line drawn")); continue
        e = ys[0]; cols.add(e["color"])
        if e["n"] < prev_n: bad.append((round(t, 1), "head went backwards", prev_n, e["n"]))
        prev_n = max(prev_n, e["n"])
        if e["runs"] != 1: bad.append((round(t, 1), "gap/split: runs", e["runs"]))
        if sc.a0 + 1 <= t < sc.a1:
            xy = [pt for run in e["runs_xy"] for pt in run]; on = sum(1 for x, y in xy if 0 <= x < W and 0 <= y < H) / max(1, len(xy))
            if on < 0.6: bad.append((round(t, 1), "path mostly off screen", round(on, 2)))
    return bad, sorted(cols)
def main():
    mode = sys.argv[1]
    if mode == "linecheck":
        timing = json.load(open(sys.argv[2])); sc = Scene3(timing, None); bad, cols = linecheck(sc, sc.a0 + 0.6, sc.t_exag_end + 40); print("LINECHECK bad_frames", bad, "colours", cols, "window", round(sc.a0 + 0.6, 1), round(sc.t_exag_end + 40, 1)); sys.exit(1 if bad else 0)
    if mode == "board":
        timing = json.load(open(sys.argv[2])); sc = Scene3(timing, None); dup = storyboard(sc, sys.argv[3]); print("dups", dup); return
    timing_p, script_p = sys.argv[2], sys.argv[3]; timing = json.load(open(timing_p)); sc = Scene3(timing, json.load(open(script_p)))
    if mode == "frame": Image.fromarray(render_frame(sc, float(sys.argv[4]))).save(sys.argv[5]); return
    ci, nc, outp = int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]; total = int(math.ceil(timing["total_seconds"] * m.FPS)); cs = int(math.ceil(total / nc)); a, b = ci * cs, min(total, (ci + 1) * cs)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(m.FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "14", "-preset", "veryfast", outp], stdin=subprocess.PIPE); t0 = time.time()
    for fr in range(a, b):
        ff.stdin.write(render_frame(sc, fr / m.FPS).tobytes())
        if (fr - a) % 50 == 0: print("frame", fr - a, "/", b - a, round(time.time() - t0), "s", flush=True)
    ff.stdin.close(); ff.wait(); print("chunk", ci, "frames", a, b, "done", round(time.time() - t0), "s")
if __name__ == "__main__": main()
