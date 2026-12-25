"""G1 v2 renderer: 1920x1080, DEM z11 (AWS Terrain Tiles), auto-cut timeline (cut every ~4-7 s), glow lines, counters, profile chart, climax ascent.
Usage: scene2.py chunk TIMING.json SCRIPT.json CHUNK_INDEX N_CHUNKS OUT.mp4     |     scene2.py frame TIMING.json SCRIPT.json T_SEC OUT.png
Env: GEO3D_W/GEO3D_H (test override), TILE_CACHE, FPS(24)."""
import json, math, os, subprocess, sys, time, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
Z, X0, Y0, NX, NY = 11, 1809, 807, 7, 9
W, H = int(os.environ.get("GEO3D_W", 1920)), int(os.environ.get("GEO3D_H", 1080)); FPS = int(os.environ.get("FPS", 24))
S = W / 1920.0
CACHE = os.environ.get("TILE_CACHE", "/tmp/geo3d_tiles"); FONT = "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf"
EXAG = 1.8
SPLAT_SOFT = False                  # v2.8: blend near-field (large splat) areas toward a blurred image so square splats do not show as blocks
PROF_BOX = (1280, 730, 560, 180)   # profile chart box in 1920x1080 units (x, y, w, h)
FUJI = (35.3606, 138.7274)
OFF_MIN, OFF_MAX = -2500.0, 3776.0   # official figures shown on screen (narration uses the same)
def tile(x, y):
    p = f"{CACHE}/{Z}_{x}_{y}.png"
    if not os.path.exists(p):
        os.makedirs(CACHE, exist_ok=True)
        with urllib.request.urlopen(f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png", timeout=30) as r: open(p, "wb").write(r.read())
    a = np.asarray(Image.open(p).convert("RGB")).astype(np.float64); return a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
def tile10(x, y):
    p = f"{CACHE}/10_{x}_{y}.png"
    if not os.path.exists(p):
        os.makedirs(CACHE, exist_ok=True)
        with urllib.request.urlopen(f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/10/{x}/{y}.png", timeout=30) as r: open(p, "wb").write(r.read())
    a = np.asarray(Image.open(p).convert("RGB")).astype(np.float64); return a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
MPP = 156543.03392 * math.cos(math.radians(35.1)) / 2 ** Z
def ll_px(lat, lon):
    n = 2 ** Z; return ((lon + 180) / 360 * n - X0) * 256, ((1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n - Y0) * 256
def px_ll(px, py):
    n = 2 ** Z; lon = (X0 + px / 256) / n * 360 - 180; lat = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * (Y0 + py / 256) / n)))); return lat, lon
def ll_xy(lat, lon, hh, ww):
    px, py = ll_px(lat, lon); return (px - ww / 2) * MPP, (hh / 2 - py) * MPP
RAMP = [(-2800, (8, 24, 70)), (-2000, (14, 46, 110)), (-800, (30, 90, 150)), (-100, (60, 130, 175)), (-1, (95, 160, 190)), (1, (70, 120, 70)), (300, (110, 150, 80)),
        (900, (160, 150, 100)), (1800, (140, 120, 100)), (2800, (170, 165, 160)), (3400, (250, 250, 252)), (4000, (255, 255, 255))]
def colour(h):
    xs = [r[0] for r in RAMP]; return np.stack([np.interp(h, xs, [r[1][c] for r in RAMP]) for c in range(3)], -1)
def shade(h, az=315, alt=38):
    gy, gx = np.gradient(h, MPP); slope = np.pi / 2 - np.arctan(np.hypot(gx, gy)); asp = np.arctan2(-gx, gy); a, l = np.radians(360 - az + 90), np.radians(alt)
    return np.clip(np.sin(l) * np.sin(slope) + np.cos(l) * np.cos(slope) * np.cos(a - asp), 0, 1)
class World:
    def __init__(self):
        h = np.vstack([np.hstack([tile(X0 + i, Y0 + j) for i in range(NX)]) for j in range(NY)])
        # z11 tiles hold bathymetry only near coasts (open sea = 0): take sea depth from z10 (upsampled 2x, bilinear) wherever z11 is not land
        bx, by = (X0 // 2), (Y0 // 2); nx10, ny10 = (X0 + NX - 1) // 2 - bx + 1, (Y0 + NY - 1) // 2 - by + 1
        h10 = np.vstack([np.hstack([tile10(bx + i, by + j) for i in range(nx10)]) for j in range(ny10)])
        up = np.asarray(Image.fromarray(h10.astype(np.float32), mode="F").resize((h10.shape[1] * 2, h10.shape[0] * 2), Image.BILINEAR)); ox, oy = (X0 - 2 * bx) * 256, (Y0 - 2 * by) * 256
        up = up[oy:oy + h.shape[0], ox:ox + h.shape[1]]; h = np.where(h > 0.5, h, np.minimum(h, up)); self.hraw = h
        col = colour(h) * (0.45 + 0.75 * shade(h))[..., None]; n0, n1 = h.shape
        d = np.minimum.reduce(np.meshgrid(np.minimum(np.arange(n1), n1 - 1 - np.arange(n1)), np.minimum(np.arange(n0), n0 - 1 - np.arange(n0)))); w = np.clip(d / 160, 0, 1); w = w * w * (3 - 2 * w)
        self.wflat = w.reshape(-1); self.h = h * w; self.col = col; self.hh, self.ww = h.shape
        a, b = [int(round(v)) for v in ll_px(35.15, 138.15)][::-1], [int(round(v)) for v in ll_px(34.55, 138.75)][::-1]
        sub = h[a[0]:b[0], a[1]:b[1]]; iy, ix = np.unravel_index(np.argmin(sub), sub.shape); self.deep_px = (a[1] + ix, a[0] + iy); self.deep = px_ll(*self.deep_px); self.deep_h = float(sub.min())
        fy, fx = [int(round(v)) for v in ll_px(*FUJI)][::-1]; self.fuji_h = float(h[fy - 8:fy + 9, fx - 8:fx + 9].max())
    def hat(self, lat, lon):
        px, py = ll_px(lat, lon); x, y = int(np.clip(px, 0, self.ww - 1)), int(np.clip(py, 0, self.hh - 1)); return float(self.h[y, x])
    def line(self, p0, p1, n=260, lift=120):
        return [(p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t) for t in np.linspace(0, 1, n)]
# ---------- cameras (lat, lon, alt_m, tgt_lat, tgt_lon, tgt_alt_m) start -> end ----------
SETUPS = {
 "bay_to_fuji": ((34.30, 138.70, 15000, 35.36, 138.73, 1500), (34.70, 138.72, 9000, 35.36, 138.73, 1800)),
 "fuji_east": ((35.22, 139.30, 9500, 35.36, 138.73, 1800), (35.26, 139.18, 7500, 35.36, 138.73, 2000)),
 "fuji_west": ((35.36, 138.12, 9000, 35.36, 138.73, 1800), (35.30, 138.22, 7000, 35.36, 138.73, 2000)),
 "izu_oblique": ((34.35, 139.30, 20000, 34.92, 138.95, 0), (34.45, 139.20, 16000, 34.95, 138.90, 0)),
 "trough_top": ((34.16, 138.66, 12000, 34.70, 138.62, -1500), (34.26, 138.68, 10000, 34.75, 138.62, -1500)),
 "plates_wide": ((33.95, 138.35, 40000, 34.85, 138.70, 0), (34.05, 138.90, 38000, 34.90, 138.72, 0)),
 "coast_west": ((34.72, 138.12, 9500, 34.90, 138.60, -1500), (34.80, 138.18, 8500, 34.95, 138.62, -1200)),
 "hakone_izu": ((35.10, 139.38, 12500, 35.28, 138.92, 1000), (35.05, 139.30, 11000, 35.28, 138.95, 1200)),
}
ORDER = {0: ["bay_to_fuji", "fuji_west"], 1: ["fuji_east", "fuji_west", "bay_to_fuji", "hakone_izu"], 2: ["coast_west", "trough_top", "bay_to_fuji", "fuji_west", "trough_top"],
         3: ["plates_wide", "trough_top", "izu_oblique", "bay_to_fuji", "plates_wide"], 4: ["izu_oblique", "hakone_izu", "plates_wide", "fuji_west"], 5: [], 6: ["plates_wide", "bay_to_fuji", "fuji_east", "plates_wide", "hakone_izu"]}
def sm(x): return x * x * (3 - 2 * x)
def basis(cam, tgt):
    f = tgt - cam; f /= np.linalg.norm(f); r = np.cross(f, [0, 0, 1.0]); r /= np.linalg.norm(r); return f, r, np.cross(r, f)
def basis_cam(cam, f): return (cam, f, np.cross(f, [0, 0, 1.0]) / np.linalg.norm(np.cross(f, [0, 0, 1.0])), np.cross(np.cross(f, [0, 0, 1.0]) / np.linalg.norm(np.cross(f, [0, 0, 1.0])), f))
def cam_from_setup(world, name, u, var=(0, 1.0)):
    a, b = SETUPS[name]
    if var != (0, 1.0):   # variant: rotate camera around its target by var[0] deg and scale the distance by var[1]
        def mv(q):
            dl, dn = q[0] - q[3], q[1] - q[4]; r_, z_ = math.radians(var[0]), var[1]; c_, s_ = math.cos(r_), math.sin(r_)
            return (q[3] + z_ * (dl * c_ - dn * s_), q[4] + z_ * (dl * s_ + dn * c_), q[2] * z_) + tuple(q[3:])
        a, b = mv(a), mv(b)
    k = [a[i] + (b[i] - a[i]) * sm(u) for i in range(6)]
    cx, cy = ll_xy(k[0], k[1], world.hh, world.ww); tx, ty = ll_xy(k[3], k[4], world.hh, world.ww)
    gy_, gx_ = int(np.clip(world.hh / 2 - cy / MPP, 0, world.hh - 1)), int(np.clip(cx / MPP + world.ww / 2, 0, world.ww - 1)); alt = max(k[2], float(world.h[gy_, gx_]) * EXAG + 7500)
    cam = np.array([cx, cy, alt]); tgt = np.array([tx, ty, k[5]]); return (cam,) + basis(cam, tgt)
# Tempo curve (seconds per cut) by section: slow open -> faster middle with a short burst -> slow for the key part -> slow close. 'ki-sho-ten-ketsu' pacing.
RHYTHM = {0: [3.2], 1: [3.2, 3.0, 3.4], 2: [2.8, 2.6, 2.2, 1.8, 1.8, 1.8, 2.6, 3.0], 3: [2.6, 2.4, 2.0, 1.7, 1.7, 1.7, 2.4, 2.8, 3.0], 4: [3.2, 3.0, 3.4], 6: [3.6, 4.0, 4.4]}
VARIANTS = [(0, 1.0), (25, 0.85), (-25, 0.9), (40, 0.8), (-40, 0.8)]
def timeline(timing, script):
    secs = timing["sections"]; segs = []; rng = np.random.default_rng(11)
    for si, sec in enumerate(secs):
        t0, t1 = sec["start"], sec["start"] + sec["duration"]
        if si == 5:
            segs.append(dict(t0=t0, t1=t1, sec=5, setup="climax")); continue
        starts = [x["start"] for x in sec["sentences"]]; pat = RHYTHM[si]; t = t0; k = 0
        while t < t1 - 0.4:
            d = pat[k % len(pat)] * float(rng.uniform(0.9, 1.1)); te = t + d
            near = [x for x in starts if abs(x - te) < 0.7 and x > t + 1.0]
            if near: te = near[0]   # cut at the start of a sentence when close
            if t1 - te < 1.2: te = t1
            te = min(te, t1); name = ORDER[si][k % len(ORDER[si])]; var = VARIANTS[(k // len(ORDER[si])) % len(VARIANTS)]
            segs.append(dict(t0=t, t1=te, sec=si, setup=name, var=var)); t = te; k += 1
    return segs
def find_sentence(timing, sec, key):
    for s in timing["sections"][sec]["sentences"]:
        if key in s["text"]: return s["start"], s["end"]
    return None
def ease(x): return float(np.clip(x, 0, 1))
class Scene:
    def __init__(self, timing, script):
        self.w = World(); self.timing = timing; self.segs = timeline(timing, script)
        a, b = ll_px(*FUJI); self.line_fd = self.w.line(self.w.deep, FUJI)   # deepest point -> summit
        hs = np.array([self.w.hat(*p) for p in self.line_fd]); self.prof = hs
        self.sec2_line = find_sentence(timing, 2, "直線距離") or (timing["sections"][2]["start"], timing["sections"][2]["start"] + 10)
        self.climb = (find_sentence(timing, 5, "上昇を開始") or (timing["sections"][5]["start"] + 10, 0))[0], (find_sentence(timing, 5, "日本最高峰") or (timing["sections"][5]["start"] + 30, 0))[1]
        # trough axis from the DEM: deepest lon per latitude row (data-derived)
        pts = []
        for lat in np.linspace(34.98, 34.55, 36):
            row = int(round(ll_px(lat, 138.5)[1])); x0, x1 = int(ll_px(lat, 138.15)[0]), int(ll_px(lat, 138.85)[0]); seg = self.w.hraw[row, x0:x1]; pts.append((lat, px_ll(x0 + int(np.argmin(seg)), row)[1]))
        n_ = len(self.prof); coast = float(np.argmax(self.prof > 0)) / (n_ - 1)
        tc = (find_sentence(timing, 5, "海岸線") or (self.climb[0] + 8, self.climb[0] + 8))[1]; tk = (find_sentence(timing, 5, "雲を突き抜け") or (self.climb[1] - 6, self.climb[1] - 6))[1]
        self.keyt = [self.climb[0], tc, tk, self.climb[1]]; self.keyp = [0.0, coast, 0.5 * (1 + coast) + 0.05, 1.0]
        self.trough = pts; self.sec3 = (timing["sections"][3]["start"], timing["sections"][3]["start"] + timing["sections"][3]["duration"])
        self.f_l, self.f_s, self.f_xs = (ImageFont.truetype(FONT, int(sz * S)) for sz in (44, 28, 22))
    def seg_at(self, t):
        for s in self.segs:
            if s["t0"] <= t < s["t1"]: return s
        return self.segs[-1]
    def climax_cam(self, t):
        t0, t1 = self.climb; p = float(np.interp(t, self.keyt, self.keyp))
        L = self.line_fd; n = len(L); i = int(p * (n - 1)); j = min(n - 1, i + 70)
        hs = np.convolve(np.pad(self.prof, (12, 12), mode="edge"), np.ones(25) / 25, mode="valid")
        alt = max(hs[max(0,i-60):j+1].max(), 0) * EXAG + 5000 + 1500 * math.sin(math.pi * p) + (9000 * ease((t - self.climb[1]) / 6.0) if t > self.climb[1] else 0)
        cx, cy = ll_xy(*L[max(0, i - 45)], self.w.hh, self.w.ww); tx, ty = ll_xy(*L[j], self.w.hh, self.w.ww); tz = hs[j] * EXAG + (200 if p < 0.9 else 900)
        cam = np.array([cx, cy, alt]); return (cam,) + basis(cam, np.array([tx, ty, tz])), p
    def camera(self, t):
        s = self.seg_at(t)
        if s["setup"] == "climax":
            if t < self.climb[0]:   # hold at the deepest point looking north (before the ascent starts)
                cam, f, r, up = self.climax_cam(self.climb[0])[0]; u = ease((t - self.seg_at(t)['t0']) / max(1.0, self.climb[0] - self.seg_at(t)['t0'])); cam = cam - f * 9000 * (1 - sm(u)) + np.array([0, 0, 1500 * (1 - u)]); return basis_cam(cam, f), 0.0
            c = self.climax_cam(min(t, self.climb[1])); return (self.climax_cam(t)[0] if t > self.climb[1] else c[0]), c[1]
        return cam_from_setup(self.w, s["setup"], ((t - s["t0"]) / max(0.1, s["t1"] - s["t0"])) * min(1.0, (s["t1"] - s["t0"]) / 9.0), s.get("var", (0, 1.0))), None
def render_points(w, col, cam, f, r, up):
    hh, ww = w.hh, w.ww; foc = 0.9 * W / (2 * math.tan(math.radians(25)))
    gx = (np.arange(ww) - ww / 2) * MPP; gy = (hh / 2 - np.arange(hh)) * MPP; X, Y = np.meshgrid(gx, gy)
    P = np.stack([X - cam[0], Y - cam[1], w.h * EXAG - cam[2]], -1).reshape(-1, 3); zc = P @ f; ok = zc > 300; z1 = np.where(ok, zc, 1)
    sx = (W / 2 + foc * (P @ r) / z1).astype(np.int32); sy = (H / 2 - foc * (P @ up) / z1).astype(np.int32)
    sel = ok & (sx >= 0) & (sx < W - 1) & (sy >= 0) & (sy < H - 1); zc, sx, sy = zc[sel], sx[sel], sy[sel]; c = col.reshape(-1, 3)[sel]
    fog = np.clip((zc - 45000) / 150000, 0, 0.85)[:, None]; c = c * (1 - fog) + np.array([200, 215, 235]) * fog
    ew = (1 - w.wflat[sel])[:, None]; gg = (sy / H)[:, None]   # map border: fade into the sky gradient of the same screen row (after fog) so no edge is visible
    c = c * (1 - ew) + (np.array([120, 160, 215]) * (1 - gg) + np.array([215, 228, 240]) * gg) * ew
    k = np.clip(np.ceil(MPP * foc / zc * 1.5).astype(np.int32), 1, 24); idx = np.repeat(np.arange(len(zc)), k * k); start = np.cumsum(k * k) - k * k
    loc = np.arange(len(idx)) - np.repeat(start, k * k); kk = k[idx]; px, py = np.clip(sx[idx] + loc % kk - kk // 2, 0, W - 1), np.clip(sy[idx] + loc // kk - kk // 2, 0, H - 1)
    order = np.argsort(-zc[idx], kind="stable"); img = np.empty((H, W, 3)); g = np.linspace(0, 1, H)[:, None, None]
    img[:] = np.array([120, 160, 215]) * (1 - g) + np.array([215, 228, 240]) * g; z = np.full((H, W), 1e12); img[py[order], px[order]] = c[idx[order]]; z[py[order], px[order]] = zc[idx[order]]
    if SPLAT_SOFT: kimg = np.zeros((H, W), np.float32); kimg[py[order], px[order]] = kk[order]
    hole = z > 1e11
    for _ in range(3):   # fill remaining pinholes from neighbours (removes sky-coloured dots inside terrain)
        pad = np.pad(~hole, 1); cnt = sum(pad[1 + dy:1 + dy + H, 1 + dx:1 + dx + W].astype(np.int32) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dx, dy) != (0, 0))
        fill = hole & (cnt >= 5)
        if not fill.any(): break
        pi = np.pad(img, ((1, 1), (1, 1), (0, 0))); acc = sum(pi[1 + dy:1 + dy + H, 1 + dx:1 + dx + W] * pad[1 + dy:1 + dy + H, 1 + dx:1 + dx + W, None] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dx, dy) != (0, 0))
        img[fill] = acc[fill] / cnt[fill][:, None]; z[fill] = 1e9; hole = hole & ~fill
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); sharp = np.asarray(im.filter(ImageFilter.GaussianBlur(0.7 * S))).astype(np.float64)
    soft = np.asarray(im.filter(ImageFilter.GaussianBlur(3.0 * S))).astype(np.float64)   # bottom band: near terrain is the flicker source -> blend to a soft version toward the bottom edge
    if SPLAT_SOFT:
        kim = Image.fromarray(np.clip(kimg * 10, 0, 255).astype(np.uint8), mode="L").filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(4 * S)); kk_ = (np.asarray(kim).astype(np.float64) / 10.0)[..., None]
        b1 = np.asarray(im.filter(ImageFilter.GaussianBlur(1.7 * S))).astype(np.float64); b2 = np.asarray(im.filter(ImageFilter.GaussianBlur(4.5 * S))).astype(np.float64)
        w1 = np.clip((kk_ - 2.0) / 5.0, 0, 1); w2 = np.clip((kk_ - 8.0) / 10.0, 0, 1); sharp = sharp * (1 - w1) + b1 * w1; sharp = sharp * (1 - 0.5 * w2) + b2 * 0.5 * w2
    ramp = np.clip((np.arange(H) / H - 0.68) / 0.22, 0, 1)[:, None, None] ** 1.3; img = sharp * (1 - ramp) + soft * ramp
    return img, z, foc
def project(w, cam, f, r, up, foc, lat, lon, hgt):
    x, y = ll_xy(lat, lon, w.hh, w.ww); p = np.array([x, y, hgt * EXAG]) - cam; zc = p @ f
    if zc < 800: return None
    return W / 2 + foc * (p @ r) / zc, H / 2 - foc * (p @ up) / zc, zc
def draw_line(sc, d, cam, f, r, up, foc, zb, pts, prog, width=1.0, color=(255, 214, 90)):
    n = max(2, int(len(pts) * prog)); xy = []
    for lat, lon in pts[:n]:
        q = project(sc.w, cam, f, r, up, foc, lat, lon, sc.w.hat(lat, lon) + 120)
        if q is None or not (0 <= q[0] < W and 0 <= q[1] < H) or q[2] > zb[int(q[1]), int(q[0])] * 1.02 + 400: xy.append(None)
        else: xy.append((q[0], q[1]))
    for wd, al in ((int(16 * S * width), 38), (int(9 * S * width), 90), (max(2, int(4 * S * width)), 255)):
        for a, b in zip(xy, xy[1:]):
            if a and b: d.line([a, b], fill=color + (al,), width=wd)
    return xy
def overlays(sc, img, z, t, seg, cam, f, r, up, foc, p_climb):
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA"); lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    sec = seg["sec"]; T = sc.timing["total_seconds"]; fade = float(np.clip(min(t, T - t) / 1.0, 0, 1)); w = sc.w
    def label(lat, lon, hgt, name, sub="", dy=0):
        q = project(w, cam, f, r, up, foc, lat, lon, hgt + 300)
        if q and 30 < q[0] < W - 420 * S and 30 < q[1] < H - 230 * S:
            d.ellipse([q[0] - 8 * S, q[1] - 8 * S, q[0] + 8 * S, q[1] + 8 * S], fill=(255, 255, 255, 255), outline=(0, 0, 0, 255)); d.text((q[0] + 18 * S, q[1] - 30 * S + dy), name, font=sc.f_l, fill=(255, 255, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0, 255))
            if sub: d.text((q[0] + 18 * S, q[1] + 22 * S + dy), sub, font=sc.f_s, fill=(255, 235, 150, 255), stroke_width=2, stroke_fill=(0, 0, 0, 255))
    if sec != 5: label(*FUJI, w.fuji_h, "富士山", "標高 3,776m")
    if sec in (2, 3, 6): label(w.deep[0], w.deep[1], w.deep_h, "この地図データ上で最も深い地点", "水深 約2,500m")
    if sec in (3, 4): label(34.95, 138.95, 300, "伊豆半島")
    a0, a1 = sc.sec2_line
    if sec == 2 and t >= a0 - 0.3:
        prog = ease((t - (a0 - 0.3)) / max(1.0, (a1 - a0) * 0.8)); xy = draw_line(sc, d, cam, f, r, up, foc, z, sc.line_fd, prog)
        if prog > 0.95:
            mid = len(sc.line_fd) // 2; q = project(w, cam, f, r, up, foc, *sc.line_fd[mid], w.hat(*sc.line_fd[mid]) + 600)
            if q: d.text((q[0], q[1]), "約90km", font=sc.f_l, fill=(255, 214, 90, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
        # mini elevation profile (DEM values; axes labelled as map-data values)
        bx, by, bw, bh = (int(v * S) for v in PROF_BOX); d.rectangle([bx, by, bx + bw, by + bh], fill=(0, 0, 0, 120)); hs = sc.prof; lo, hi = hs.min(), hs.max(); n = max(2, int(len(hs) * prog))
        pts = [(bx + i / (len(hs) - 1) * bw, by + bh - (hs[i] - lo) / (hi - lo) * (bh - 20 * S) - 10 * S) for i in range(n)]
        if len(pts) > 1: d.line(pts, fill=(255, 214, 90, 255), width=max(2, int(4 * S)))
        d.text((bx + 8 * S, by + 4 * S), "標高の断面(この地図データ上)", font=sc.f_xs, fill=(255, 255, 255, 255)); d.text((bx + 8 * S, by + bh - 28 * S), "海底", font=sc.f_xs, fill=(180, 220, 255, 255)); d.text((bx + bw - 60 * S, by + 4 * S), "山頂", font=sc.f_xs, fill=(255, 255, 255, 255))
    ta, tb = sc.sec3
    if sec in (2, 3):   # trough axis (data-derived), thick neon line: from section 2 start through section 3
        st = sc.timing["sections"][sec]["start"] + (1.0 if sec == 2 else 0.0)
        draw_line(sc, d, cam, f, r, up, foc, z, sc.trough, ease((t - st) / 3.0), 1.7, (90, 230, 255))
    if sec == 5:
        t0, t1 = sc.climb; p = p_climb if p_climb is not None else 0.0
        hs = sc.prof; hq = np.interp(p, np.linspace(0, 1, len(hs)), hs); frac = (hq - hs.min()) / (hs.max() - hs.min()); val = OFF_MIN + frac * (OFF_MAX - OFF_MIN)
        if t >= t0 - 0.5:
            s = f"{val:+,.0f} m".replace("+", "+") ; d.rectangle([W - 640 * S, 110 * S, W - 60 * S, 230 * S], fill=(0, 0, 0, 130))
            d.text((W - 600 * S, 124 * S), s, font=ImageFont.truetype(FONT, int(78 * S)), fill=(255, 235, 120, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
        if t < t0: d.text((60 * S, 120 * S), "この地図データ上で最も深い地点\n水深 約2,500m", font=sc.f_l, fill=(255, 255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
        if t > t1 - 0.2:
            d.text((W - 700 * S, 250 * S), "約6,000mの落差", font=ImageFont.truetype(FONT, int(90 * S)), fill=(255, 235, 120, 255), stroke_width=5, stroke_fill=(0, 0, 0, 255))
        label(*FUJI, w.fuji_h, "富士山", "標高 3,776m")
    if t < 6.5: d.text((60 * S, 50 * S), "富士山と駿河湾 ― 約6,000mの落差", font=ImageFont.truetype(FONT, int(54 * S)), fill=(255, 255, 255, int(255 * fade)), stroke_width=4, stroke_fill=(0, 0, 0, int(255 * fade)))
    if os.environ.get("GEO3D_NO_CREDIT") != "1":   # in v2.4 the credit bar is drawn in the assemble step (over the dark bottom band)
        cr = "標高データ: SRTM/GMTED2010・ETOPO1 (AWS Terrain Tiles)  地形は縦に1.8倍強調"; bw = d.textlength(cr, font=sc.f_xs)
        d.rectangle([12 * S, H - 46 * S, 12 * S + bw + 24 * S, H - 14 * S], fill=(0, 0, 0, 120)); d.text((24 * S, H - 42 * S), cr, font=sc.f_xs, fill=(255, 255, 255, 235))
    im = Image.alpha_composite(im, lay); return np.asarray(im.convert("RGB"))
def frame(sc, t):
    cam, f, r, up, p = sc.camera(t)[0] + (None,) if False else None, None, None, None, None
def render_frame(sc, t):
    c = sc.camera(t); (cam, f, r, up), p = (c[0][0], c[0][1], c[0][2], c[0][3]), c[1]
    img, z, foc = render_points(sc.w, sc.w.col, cam, f, r, up); return overlays(sc, img, z, t, sc.seg_at(t), cam, f, r, up, foc, p)
def main():
    mode, timing_p, script_p = sys.argv[1], sys.argv[2], sys.argv[3]; timing = json.load(open(timing_p)); sc = Scene(timing, json.load(open(script_p)))
    if mode == "frame": Image.fromarray(render_frame(sc, float(sys.argv[4]))).save(sys.argv[5]); return
    ci, nc, out = int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]; total = int(math.ceil(timing["total_seconds"] * FPS)); cs = int(math.ceil(total / nc)); a, b = ci * cs, min(total, (ci + 1) * cs)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "14", "-preset", "veryfast", out], stdin=subprocess.PIPE)
    t0 = time.time()
    for fr in range(a, b):
        ff.stdin.write(render_frame(sc, fr / FPS).tobytes())
        if (fr - a) % 50 == 0: print("frame", fr - a, "/", b - a, round(time.time() - t0), "s", flush=True)
    ff.stdin.close(); ff.wait(); print("chunk", ci, "frames", a, b, "done", round(time.time() - t0), "s")
if __name__ == "__main__": main()
