"""G2 renderer (Dead Sea / Jordan rift) on the v2.4 engine: reuses scene2 (splat renderer, camera variants, edge fade, bottom soften) with G2 data/overlays.
Usage like scene2.py: scene2_g2.py chunk TIMING SCRIPT IDX N OUT | frame TIMING SCRIPT T OUT.   Env: GEO3D_W/H, FPS, GEO3D_NO_CREDIT (ignored: credit is drawn at assemble)."""
import json, math, os, subprocess, sys, time
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene2 as m
W, H, S = m.W, m.H, m.S
m.Z, m.X0, m.Y0, m.NX, m.NY = 10, 611, 412, 5, 8
m.MPP = 156543.03392 * math.cos(math.radians(31.7)) / 2 ** m.Z
RAMP = [(-460, (70, 25, 130)), (-380, (70, 60, 175)), (-250, (55, 105, 205)), (-100, (50, 165, 215)), (-1, (110, 205, 175)), (50, (200, 215, 120)), (300, (240, 195, 85)), (800, (236, 140, 60)), (1300, (210, 90, 50)), (2000, (165, 50, 40))]
SEA = np.array([25, 60, 120])
DEAD = (31.50, 35.50); GAL = (32.82, 35.60)
OFF_DEAD, OFF_GAL = -430.0, -210.0
m.SETUPS = {
 "rift_south": ((30.90, 35.20, 26000, 31.60, 35.50, -300), (31.10, 35.90, 24000, 31.60, 35.50, -300)),
 "rift_north": ((32.90, 35.30, 24000, 31.80, 35.50, -300), (32.70, 35.90, 22000, 31.80, 35.50, -300)),
 "basin_east": ((31.40, 36.30, 12000, 31.50, 35.50, -300), (31.70, 36.25, 11000, 31.50, 35.50, -350)),
 "basin_west": ((31.50, 34.85, 14000, 31.50, 35.50, -300), (31.20, 34.90, 12000, 31.50, 35.50, -350)),
 "wide_med": ((31.20, 34.85, 40000, 31.90, 35.60, 0), (31.40, 35.00, 36000, 31.90, 35.60, 0)),
 "galilee": ((32.35, 35.20, 14000, 32.80, 35.60, -150), (32.50, 35.90, 12000, 32.75, 35.60, -150)),
}
ORDER = {0: ["wide_med", "basin_east", "rift_south"], 1: ["rift_north", "rift_south", "basin_west", "galilee"], 2: ["rift_south", "basin_east", "basin_west", "wide_med", "rift_north"],
         3: ["galilee", "rift_north", "basin_east", "basin_west", "rift_south"], 4: ["basin_east", "rift_south", "basin_west", "rift_north", "wide_med"], 5: ["wide_med", "basin_east", "rift_south"]}
RHYTHM = {0: [3.2, 3.4, 3.0], 1: [3.0, 2.8, 2.6], 2: [2.6, 2.4, 2.0, 1.8, 1.8, 1.8, 2.4, 2.8], 3: [3.0, 2.8, 2.6], 4: [3.0, 2.8, 2.4, 2.4, 3.0], 5: [3.6, 4.0, 4.4]}
def grid_ll(h):
    lat = np.array([m.px_ll(0, y)[0] for y in range(h.shape[0])]); lon = np.array([m.px_ll(x, 0)[1] for x in range(h.shape[1])]); return lat, lon
class World2(m.World):
    def __init__(self):
        h = np.vstack([np.hstack([m.tile(m.X0 + i, m.Y0 + j) for i in range(m.NX)]) for j in range(m.NY)]); self.hraw = h; n0, n1 = h.shape; lat, lon = grid_ll(h)
        xs = [r[0] for r in RAMP]; col = np.stack([np.interp(h, xs, [r[1][c] for r in RAMP]) for c in range(3)], -1)
        sea = (h < -2) & (lon[None, :] < 35.03) & (lat[:, None] > 32.55); col[sea] = SEA
        col = col * (0.5 + 0.7 * m.shade(h))[..., None]
        d = np.minimum.reduce(np.meshgrid(np.minimum(np.arange(n1), n1 - 1 - np.arange(n1)), np.minimum(np.arange(n0), n0 - 1 - np.arange(n0)))); w = np.clip(d / 90, 0, 1); w = w * w * (3 - 2 * w)
        self.wflat = w.reshape(-1); self.h = h * w; self.col = col; self.hh, self.ww = h.shape
        a, b = [int(round(v)) for v in m.ll_px(31.85, 35.30)][::-1], [int(round(v)) for v in m.ll_px(31.00, 35.70)][::-1]
        sub = h[a[0]:b[0], a[1]:b[1]]; iy, ix = np.unravel_index(np.argmin(sub), sub.shape); lake = sub[sub < -350]; self.deep = m.px_ll(a[1] + ix, a[0] + iy); self.deep_h = float(np.median(lake)) if lake.size else float(sub.min()); self.deep_min = float(sub.min())
        g = [int(round(v)) for v in m.ll_px(*GAL)][::-1]; self.gal_h = float(h[g[0] - 3:g[0] + 4, g[1] - 3:g[1] + 4].min())
def find_sentence(timing, sec, key, end=False):
    for s in timing["sections"][sec]["sentences"]:
        if key in s["text"]: return s["end"] if end else s["start"]
    return None
class Scene2:
    def __init__(self, timing, script):
        self.w = World2(); self.timing = timing; w = self.w; T1 = timing["sections"][1]
        self.ds = find_sentence(timing, 1, "カメラを下げ") or T1["start"] + 30; self.de = find_sentence(timing, 1, "湖面が現れ", True) or self.ds + 20
        self.tm = find_sentence(timing, 1, "海面ライン", True) or 0.5 * (self.ds + self.de)
        self.s1_end = T1["start"] + T1["duration"]
        # rift axis: lowest DEM point per latitude row between lon 35.0 and 36.0 (data-derived)
        pts = []
        for lat in np.linspace(33.0, 30.9, 60):
            row = int(round(m.ll_px(lat, 35.5)[1])); x0, x1 = int(m.ll_px(lat, 35.0)[0]), int(m.ll_px(lat, 36.0)[0]); seg = w.hraw[row, x0:x1]; low = np.where(seg <= np.percentile(seg, 3) + 8)[0]; pts.append((lat, x0 + float(np.mean(low)), row))
        xs_ = np.array([q[1] for q in pts]); k = 9; pad = np.pad(xs_, (k // 2, k // 2), mode="edge"); med = np.array([np.median(pad[i:i + k]) for i in range(len(xs_))]); pad2 = np.pad(med, (3, 3), mode="edge"); sm_ = np.convolve(pad2, np.ones(7) / 7, mode="valid")
        self.rift = [(q[0], m.px_ll(float(x), q[2])[1]) for q, x in zip(pts, sm_)]
        # descent track: Mediterranean side -> Dead Sea (DEM samples)
        self.track = w.line((31.78, 34.85), (31.50, 36.10), n=260); self.prof = np.array([w.hat(*p) for p in self.track]); self.i_end = int(0.52 * (len(self.track) - 1)); neg = np.where(self.prof < 0)[0]; frac0 = float(neg[0]) / self.i_end if len(neg) else 0.6
        self.keyt = [self.ds, self.tm, self.de]; self.keyp = [0.0, min(max(frac0, 0.3), 0.85), 1.0]
        self.segs = self.timeline()
        self.f_l, self.f_s, self.f_xs = m.ImageFont.truetype(m.FONT, int(44 * S)), m.ImageFont.truetype(m.FONT, int(28 * S)), m.ImageFont.truetype(m.FONT, int(22 * S))
    def timeline(self):
        segs = []; rng = np.random.default_rng(12)
        def cuts(si, t0, t1, k0=0):
            starts = [x["start"] for x in self.timing["sections"][si]["sentences"]]; pat = RHYTHM[si]; t = t0; k = k0
            while t < t1 - 0.4:
                te = t + pat[k % len(pat)] * float(rng.uniform(0.9, 1.1)); near = [x for x in starts if abs(x - te) < 0.7 and x > t + 1.0]
                if near: te = near[0]
                if t1 - te < 1.2: te = t1
                te = min(te, t1); name = ORDER[si][k % len(ORDER[si])]; var = m.VARIANTS[(k // len(ORDER[si])) % len(m.VARIANTS)]; segs.append(dict(t0=t, t1=te, sec=si, setup=name, var=var)); t = te; k += 1
            return k
        for si, sec in enumerate(self.timing["sections"]):
            t0, t1 = sec["start"], sec["start"] + sec["duration"]
            if si == 1: k = cuts(1, t0, self.ds); segs.append(dict(t0=self.ds, t1=self.de, sec=1, setup="descent")); cuts(1, self.de, t1, k)
            else: cuts(si, t0, t1)
        return segs
    def seg_at(self, t):
        for s in self.segs:
            if s["t0"] <= t < s["t1"]: return s
        return self.segs[-1]
    def descent_cam(self, t):
        p = float(np.interp(t, self.keyt, self.keyp)); L = self.track; n = len(L); i = int(p * self.i_end); j = min(n - 1, i + 100)
        hs = np.convolve(np.pad(self.prof, (12, 12), mode="edge"), np.ones(25) / 25, mode="valid"); w = self.w
        alt = max(float(hs[max(0, i - 60):j + 1].max()), 0.0) * m.EXAG + 9000 + 1500 * math.sin(math.pi * p)
        cx, cy = m.ll_xy(*L[max(0, i - 45)], w.hh, w.ww); tx, ty = m.ll_xy(*L[j], w.hh, w.ww); tz = hs[j] * m.EXAG - 200
        cam = np.array([cx, cy, alt]); return (cam,) + m.basis(cam, np.array([tx, ty, tz])), p
    def camera(self, t):
        s = self.seg_at(t)
        if s["setup"] == "descent": return self.descent_cam(min(max(t, self.ds), self.de))
        return m.cam_from_setup(self.w, s["setup"], ((t - s["t0"]) / max(0.1, s["t1"] - s["t0"])) * min(1.0, (s["t1"] - s["t0"]) / 9.0), s.get("var", (0, 1.0))), None
def plane_mask(sc, cam, f, r, up, foc, zb, alpha_img):
    ys, xs = np.mgrid[0:H, 0:W]; xn = (xs - W / 2) / foc; yn = -(ys - H / 2) / foc; dz = f[2] + xn * r[2] + yn * up[2]
    ok = dz < -1e-6; tt = np.where(ok, -cam[2] / np.where(ok, dz, -1), 0)
    px = cam[0] + tt * (f[0] + xn * r[0] + yn * up[0]); py = cam[1] + tt * (f[1] + xn * r[1] + yn * up[1])
    hw, hh_ = sc.w.ww / 2 * m.MPP * 0.96, sc.w.hh / 2 * m.MPP * 0.96; inside = ok & (tt > 300) & (np.abs(px) < hw) & (np.abs(py) < hh_)
    under = inside & (tt < zb); line = inside & (np.abs(zb - tt) < 0.006 * tt); return under, line
def overlays(sc, img, z, t, seg, cam, f, r, up, foc, p):
    w = sc.w; sec = seg["sec"]; T = sc.timing["total_seconds"]; fade = float(np.clip(min(t, T - t) / 1.0, 0, 1))
    if sec == 1 and t >= sc.ds:   # sea-level plane (0 m), as the narration describes
        under, line = plane_mask(sc, cam, f, r, up, foc, z, None); a = float(np.clip((t - sc.ds) / 1.5, 0, 1)); col = np.array([90, 200, 255.0])
        img = np.where(under[..., None], img * (1 - 0.2 * a) + col * 0.2 * a, img); img = np.where(line[..., None] & ~under[..., None] | line[..., None], img * (1 - 0.8 * a) + np.array([200, 245, 255.0]) * 0.8 * a, img)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA"); lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    def label(lat, lon, hgt, name, sub="", dy=0):
        q = m.project(w, cam, f, r, up, foc, lat, lon, hgt + 300)
        if q and 30 < q[0] < W - 420 * S and 30 < q[1] < H - 230 * S:
            d.ellipse([q[0] - 8 * S, q[1] - 8 * S, q[0] + 8 * S, q[1] + 8 * S], fill=(255, 255, 255, 255), outline=(0, 0, 0, 255)); d.text((q[0] + 18 * S, q[1] - 30 * S + dy), name, font=sc.f_l, fill=(255, 255, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0, 255))
            if sub: d.text((q[0] + 18 * S, q[1] + 22 * S + dy), sub, font=sc.f_s, fill=(255, 235, 150, 255), stroke_width=2, stroke_fill=(0, 0, 0, 255))
    if sec in (0, 1, 2, 3, 4, 5): label(w.deep[0], w.deep[1], w.deep_h, "死海", "湖面 約−430m")
    if sec in (1, 3): label(*GAL, w.gal_h, "ガリラヤ湖", "約−210m")
    st = sc.timing["sections"][sec]["start"]
    if sec in (1, 2):   # rift axis (data-derived, lowest point per latitude)
        m.draw_line(sc, d, cam, f, r, up, foc, z, sc.rift, m.ease((t - (st + (3.0 if sec == 1 else 0.0))) / 3.5), 1.7, (255, 214, 90))
    if sec == 3:
        river = [q for q in sc.rift if 31.78 <= q[0] <= 32.72]; m.draw_line(sc, d, cam, f, r, up, foc, z, river, m.ease((t - st) / 3.0), 1.7, (90, 230, 255))
        q = m.project(w, cam, f, r, up, foc, 32.25, 35.6, 200)
        if q: d.text((q[0] + 20 * S, q[1]), "ヨルダン川など(流入)", font=sc.f_s, fill=(160, 240, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0, 255))
        q = m.project(w, cam, f, r, up, foc, 31.08, 35.5, w.deep_h + 300)
        if q: d.text((q[0] - 150 * S, q[1] + 30 * S), "外へ流れ出る川はない", font=sc.f_s, fill=(255, 235, 150, 255), stroke_width=3, stroke_fill=(0, 0, 0, 255))
    if seg["setup"] == "descent":
        hs = sc.prof; v = float(hs[int(p * sc.i_end)]); v = v * (-OFF_DEAD / max(1.0, -w.deep_h)) if v < 0 else v; v = max(v, OFF_DEAD)
        d.rectangle([W - 660 * S, 110 * S, W - 60 * S, 230 * S], fill=(0, 0, 0, 130)); d.text((W - 620 * S, 124 * S), f"{v:+,.0f} m".replace("+", "+"), font=m.ImageFont.truetype(m.FONT, int(78 * S)), fill=(255, 235, 120, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
        d.text((W - 640 * S, 236 * S), "地図データ上の標高(海面=0m)", font=sc.f_xs, fill=(255, 255, 255, 230), stroke_width=2, stroke_fill=(0, 0, 0, 200))
    if sec == 4:
        d.rectangle([W - 760 * S, 90 * S, W - 40 * S, 330 * S], fill=(0, 0, 0, 120)); lines = ["死海の湖面(報告・報道値)", "1930年ごろ 約−390m", "2010年代半ば 約−430m超", "近年の報道 約−439m"]
        for k, s_ in enumerate(lines): d.text((W - 730 * S, (100 + k * 56) * S), s_, font=sc.f_s if k else sc.f_l, fill=(255, 235, 150, 255) if k else (255, 255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0, 255))
    if t < 6.5: d.text((60 * S, 50 * S), "死海と大地溝帯 ― 海面下430mの謎", font=m.ImageFont.truetype(m.FONT, int(54 * S)), fill=(255, 255, 255, int(255 * fade)), stroke_width=4, stroke_fill=(0, 0, 0, int(255 * fade)))
    return np.asarray(Image.alpha_composite(im, lay).convert("RGB"))
def render_frame(sc, t):
    c = sc.camera(t); (cam, f, r, up), p = (c[0][0], c[0][1], c[0][2], c[0][3]), c[1]
    img, z, foc = m.render_points(sc.w, sc.w.col, cam, f, r, up); return overlays(sc, img, z, t, sc.seg_at(t), cam, f, r, up, foc, p)
def main():
    mode, timing_p, script_p = sys.argv[1], sys.argv[2], sys.argv[3]; timing = json.load(open(timing_p)); sc = Scene2(timing, json.load(open(script_p)))
    if mode == "frame": Image.fromarray(render_frame(sc, float(sys.argv[4]))).save(sys.argv[5]); return
    ci, nc, out = int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]; total = int(math.ceil(timing["total_seconds"] * m.FPS)); cs = int(math.ceil(total / nc)); a, b = ci * cs, min(total, (ci + 1) * cs)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(m.FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "14", "-preset", "veryfast", out], stdin=subprocess.PIPE); t0 = time.time()
    for fr in range(a, b):
        ff.stdin.write(render_frame(sc, fr / m.FPS).tobytes())
        if (fr - a) % 50 == 0: print("frame", fr - a, "/", b - a, round(time.time() - t0), "s", flush=True)
    ff.stdin.close(); ff.wait(); print("chunk", ci, "frames", a, b, "done", round(time.time() - t0), "s")
if __name__ == "__main__": main()
