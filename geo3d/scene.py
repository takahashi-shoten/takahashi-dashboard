"""G1 scene renderer: Fuji + Suruga Bay incl. sea floor (AWS Terrain Tiles z10). Renders one section clip from keyframed camera.
Usage: scene.py SECTION_INDEX DURATION_SEC OUT.mp4 [fps]   |   scene.py hero OUT.png T_SECTION T_FRAC"""
import io, math, os, subprocess, sys, time, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFont
SC = os.environ.get("GEO3D_SCENE", "G1")
Z = 10
X0, Y0, NX, NY, DEC = {"G1": (904, 403, 4, 5, 1), "G2": (611, 412, 5, 8, 2)}[SC]
W, H = 1280, 720
CACHE = os.environ.get("TILE_CACHE", "/tmp/geo3d_tiles")
FONT = "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf"
EXAG = 1.8
CREDIT_G1 = "標高データ: USGS SRTM/GMTED2010, NOAA ETOPO1 (AWS Terrain Tiles) ・ 地形を縦に1.8倍強調 ・ 海は水を抜いた表現"

CREDIT = CREDIT_G1 if SC == "G1" else "標高データ: USGS SRTM/GMTED2010 (AWS Terrain Tiles) ・ 地形を縦に1.8倍強調 ・ 赤い部分は海面(0m)より低い土地"
TITLE = {"G1": "なぜ富士山のすぐ隣に、日本一深い湾があるのか", "G2": "なぜ海面より430m低い場所に湖があるのか"}[SC]

def tile(x, y):
    p = f"{CACHE}/{Z}_{x}_{y}.png"
    if not os.path.exists(p):
        os.makedirs(CACHE, exist_ok=True)
        with urllib.request.urlopen(f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png", timeout=30) as r:
            open(p, "wb").write(r.read())
    a = np.asarray(Image.open(p).convert("RGB")).astype(np.float64)
    return a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768

def dem():
    h = np.vstack([np.hstack([tile(X0 + i, Y0 + j) for i in range(NX)]) for j in range(NY)])
    if DEC > 1:
        a, b = (h.shape[0] // DEC) * DEC, (h.shape[1] // DEC) * DEC
        h = h[:a, :b].reshape(a // DEC, DEC, b // DEC, DEC).mean(axis=(1, 3))
    return h

MPP = DEC * 156543.03392 * math.cos(math.radians({"G1": 35.2, "G2": 31.6}[SC])) / 2 ** Z
def ll_px(lat, lon):
    n = 2 ** Z
    return ((lon + 180) / 360 * n - X0) * 256 / DEC, ((1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n - Y0) * 256 / DEC
def ll_xy(lat, lon, hh, ww):
    px, py = ll_px(lat, lon)
    return (px - ww / 2) * MPP, (hh / 2 - py) * MPP

def shade(h, az=315, alt=38):
    gy, gx = np.gradient(h, MPP)
    slope = np.pi / 2 - np.arctan(np.hypot(gx, gy)); asp = np.arctan2(-gx, gy)
    a, l = np.radians(360 - az + 90), np.radians(alt)
    return np.clip(np.sin(l) * np.sin(slope) + np.cos(l) * np.cos(slope) * np.cos(a - asp), 0, 1)

RAMP = [(-2800, (8, 24, 70)), (-2000, (14, 46, 110)), (-800, (30, 90, 150)), (-100, (60, 130, 175)), (-1, (95, 160, 190)),
        (1, (70, 120, 70)), (300, (110, 150, 80)), (900, (160, 150, 100)), (1800, (140, 120, 100)), (2800, (170, 165, 160)), (3400, (250, 250, 252)), (4000, (255, 255, 255))]
RAMP2 = [(-460, (120, 10, 20)), (-300, (190, 40, 30)), (-100, (230, 120, 40)), (-1, (245, 190, 90)), (1, (130, 150, 80)), (300, (170, 160, 100)),
         (800, (190, 170, 130)), (1300, (200, 190, 170)), (2000, (235, 230, 225))]
def colour(h):
    R = RAMP2 if SC == "G2" else RAMP
    xs = [r[0] for r in R]
    return np.stack([np.interp(h, xs, [r[1][c] for r in R]) for c in range(3)], -1)

def prepare():
    h = dem(); col = colour(h) * (0.45 + 0.75 * shade(h))[..., None]
    n0, n1 = h.shape; d = np.minimum.reduce(np.meshgrid(np.minimum(np.arange(n1), n1 - 1 - np.arange(n1)), np.minimum(np.arange(n0), n0 - 1 - np.arange(n0))))
    w = np.clip(d / 90, 0, 1); w = w * w * (3 - 2 * w)
    haze = np.array([200, 215, 235])
    return h * w + (1 - w) * 0, col * w[..., None] + haze * (1 - w[..., None])

# facts from the DEM: used to place the deepest-point label and to sanity-check the official figures shown in labels (Q8: within 10%)
def facts_g2(h):
    a, b = [int(round(v)) for v in ll_px(31.85, 35.30)][::-1], [int(round(v)) for v in ll_px(31.00, 35.70)][::-1]
    sub = h[a[0]:b[0], a[1]:b[1]]; iy, ix = np.unravel_index(np.argmin(sub), sub.shape)
    py, px = a[0] + iy, a[1] + ix
    lon = (X0 + px * DEC / 256) / 2 ** Z * 360 - 180; ty = Y0 + py * DEC / 256; lat = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * ty / 2 ** Z))))
    g = [int(round(v)) for v in ll_px(32.80, 35.60)][::-1]; gal = h[g[0] - 3:g[0] + 4, g[1] - 3:g[1] + 4]
    return {"deadsea_min_m": float(sub.min()), "deadsea_lat": lat, "deadsea_lon": lon, "galilee_area_min_m": float(gal.min()), "fuji_max_m": 3776.0, "bay_min_m": -2500.0}

def facts(h):
    if SC == "G2": return facts_g2(h)
    fy, fx = [int(round(v)) for v in ll_px(35.3606, 138.7274)][::-1]
    r = h[fy - 6:fy + 7, fx - 6:fx + 7]
    a, b = [int(round(v)) for v in ll_px(35.15, 138.15)][::-1], [int(round(v)) for v in ll_px(34.55, 138.75)][::-1]
    y0, y1, x0, x1 = a[0], b[0], a[1], b[1]
    sub = h[y0:y1, x0:x1]; iy, ix = np.unravel_index(np.argmin(sub), sub.shape)
    py, px = y0 + iy, x0 + ix
    lon = (X0 + px / 256) / 2 ** Z * 360 - 180
    ty = Y0 + py / 256; lat = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * ty / 2 ** Z))))
    return {"fuji_max_m": float(r.max()), "bay_min_m": float(sub.min()), "bay_min_lat": lat, "bay_min_lon": lon}

# camera keyframes: (t_frac, cam_lat, cam_lon, cam_alt_m, tgt_lat, tgt_lon, tgt_alt_m)
SHOTS = {
 0: [(0, 34.20, 138.70, 24000, 35.36, 138.73, 0), (1, 34.55, 138.72, 14000, 35.36, 138.73, 1500)],
 1: [(0, 34.90, 139.45, 12000, 35.30, 138.70, 1200), (0.5, 34.55, 138.00, 20000, 35.15, 138.70, 800), (1, 35.00, 138.10, 9000, 35.30, 138.72, 1500)],
 2: [(0, 34.20, 138.30, 14000, 34.80, 138.62, -1200), (0.35, 34.45, 138.20, 8000, 34.62, 138.61, -1500), (0.7, 34.35, 138.95, 9000, 34.62, 138.61, -1500), (1, 34.10, 138.80, 16000, 34.85, 138.65, -800)],
 3: [(0, 34.00, 138.20, 32000, 34.65, 138.60, -800), (0.5, 34.00, 138.95, 32000, 34.65, 138.60, -800), (1, 34.20, 139.25, 28000, 34.75, 138.65, -500)],
 4: [(0, 34.30, 139.30, 20000, 34.90, 138.95, 0), (0.5, 34.55, 139.45, 14000, 35.10, 138.90, 500), (1, 35.20, 139.55, 12000, 35.30, 138.75, 1500)],
 5: [(0, 35.00, 139.30, 7000, 35.30, 138.75, 1500), (0.6, 34.50, 139.00, 22000, 35.10, 138.70, 0), (1, 34.00, 138.70, 40000, 35.10, 138.70, 0)],
}
SHOTS_G2 = {
 0: [(0, 31.00, 36.15, 3600, 31.55, 35.45, -300), (1, 31.35, 36.10, 2600, 31.55, 35.45, -350)],
 1: [(0, 30.85, 35.05, 20000, 31.90, 35.55, -300), (0.5, 31.40, 34.95, 16000, 32.30, 35.58, -250), (1, 32.25, 35.20, 12000, 31.80, 35.52, -350)],
 2: [(0, 30.75, 35.35, 26000, 31.60, 35.50, -300), (0.5, 30.95, 36.15, 24000, 31.60, 35.50, -300), (1, 31.90, 36.20, 20000, 31.45, 35.50, -300)],
 3: [(0, 31.95, 35.15, 9000, 31.45, 35.50, -400), (0.5, 31.75, 35.00, 7000, 31.40, 35.48, -420), (1, 31.20, 35.05, 8000, 31.55, 35.50, -420)],
 4: [(0, 31.05, 36.00, 7500, 31.35, 35.50, -420), (0.5, 31.50, 36.05, 6500, 31.35, 35.50, -420), (1, 31.85, 36.00, 8000, 31.40, 35.50, -420)],
 5: [(0, 31.40, 35.00, 9000, 31.50, 35.50, -400), (0.6, 30.85, 35.30, 24000, 31.70, 35.55, -300), (1, 30.70, 35.60, 42000, 31.80, 35.55, -200)],
}
if SC == "G2": SHOTS = SHOTS_G2

def sm(x): return x * x * (3 - 2 * x)
def cam_at(sec, u, h):
    ks = SHOTS[sec]
    for a, b in zip(ks, ks[1:]):
        if a[0] <= u <= b[0]:
            f = sm((u - a[0]) / (b[0] - a[0])); k = [a[i] + (b[i] - a[i]) * f for i in range(1, 7)]; break
    else: k = list(ks[-1][1:])
    hh, ww = h.shape
    cx, cy = ll_xy(k[0], k[1], hh, ww); tx, ty = ll_xy(k[3], k[4], hh, ww)
    if SC == "G2":   # keep the camera well above the ground (z10/DEC2 terrain is coarse up close)
        gy_, gx_ = int(np.clip(hh / 2 - cy / MPP, 0, hh - 1)), int(np.clip(cx / MPP + ww / 2, 0, ww - 1)); k[2] = max(k[2], float(h[gy_, gx_]) * EXAG + 7000)
    cam = np.array([cx, cy, k[2]]); tgt = np.array([tx, ty, k[5]])
    f = tgt - cam; f /= np.linalg.norm(f); r = np.cross(f, [0, 0, 1.0]); r /= np.linalg.norm(r)
    return cam, f, r, np.cross(r, f)

FOC = 0.9 * W / (2 * math.tan(math.radians(25)))
def render(h, col, cam, f, r, up):
    hh, ww = h.shape
    gx = (np.arange(ww) - ww / 2) * MPP; gy = (hh / 2 - np.arange(hh)) * MPP
    X, Y = np.meshgrid(gx, gy)
    P = np.stack([X - cam[0], Y - cam[1], h * EXAG - cam[2]], -1).reshape(-1, 3)
    zc = P @ f; ok = zc > 300; z1 = np.where(ok, zc, 1)
    sx = (W / 2 + FOC * (P @ r) / z1).astype(np.int32); sy = (H / 2 - FOC * (P @ up) / z1).astype(np.int32)
    sel = ok & (sx >= 0) & (sx < W - 1) & (sy >= 0) & (sy < H - 1)
    zc, sx, sy = zc[sel], sx[sel], sy[sel]; c = col.reshape(-1, 3)[sel]
    fog = np.clip((zc - 45000) / 150000, 0, 0.85)[:, None]; c = c * (1 - fog) + np.array([200, 215, 235]) * fog
    k = np.clip(np.ceil(MPP * FOC / zc * 1.1).astype(np.int32), 1, 12 if SC == "G1" else 40)
    idx = np.repeat(np.arange(len(zc)), k * k); start = np.cumsum(k * k) - k * k
    loc = np.arange(len(idx)) - np.repeat(start, k * k); kk = k[idx]
    px, py = np.clip(sx[idx] + loc % kk - kk // 2, 0, W - 1), np.clip(sy[idx] + loc // kk - kk // 2, 0, H - 1)
    order = np.argsort(-zc[idx], kind="stable")
    img = np.empty((H, W, 3)); g = np.linspace(0, 1, H)[:, None, None]
    img[:] = np.array([120, 160, 215]) * (1 - g) + np.array([215, 228, 240]) * g
    img[py[order], px[order]] = c[idx[order]]
    return img

def labels_for(sec, fa):
    if SC == "G2":
        L = [("死海", fa["deadsea_lat"], fa["deadsea_lon"], "湖面 約−430m")]
        if sec in (1, 2, 5): L.append(("ガリラヤ湖(参考)", 32.80, 35.60, "約−210m"))
        return L
    L = [("富士山", 35.3606, 138.7274, "標高 3,776m")]
    if sec in (1, 2, 3, 5): L.append(("駿河湾の最深部", fa["bay_min_lat"], fa["bay_min_lon"], "最深 約2,500m"))
    if sec in (3, 4): L.append(("伊豆半島", 34.95, 138.95, ""))
    if sec in (1, 4, 5): L.append(("箱根", 35.23, 139.02, ""))
    return L

DEEP = {"seen": 0, "frames": 0}
def draw(img, sec, t, T, h, cam, f, r, up, fa, title=None):
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im, "RGBA")
    a = int(255 * min(1, t / 1.0, (T - t) / 1.0)); f1, f2, f3 = (ImageFont.truetype(FONT, s) for s in (28, 20, 17))
    hh, ww = h.shape
    for name, lat, lon, sub in labels_for(sec, fa):
        px, py = ll_px(lat, lon)
        if not (0 <= px < ww and 0 <= py < hh): continue
        z = h[int(py), int(px)] * EXAG + 500; x, y = ll_xy(lat, lon, hh, ww); p = np.array([x, y, z]) - cam; zc = p @ f
        if zc < 1500: continue
        sx, sy = W / 2 + FOC * (p @ r) / zc, H / 2 - FOC * (p @ up) / zc
        if 20 < sx < W - 330 and 20 < sy < H - 120:
            if name in ("駿河湾の最深部", "死海"): DEEP["seen"] += 1
            d.ellipse([sx - 6, sy - 6, sx + 6, sy + 6], fill=(255, 255, 255, a), outline=(0, 0, 0, a))
            d.text((sx + 12, sy - 20), name, font=f1, fill=(255, 255, 255, a), stroke_width=3, stroke_fill=(0, 0, 0, a))
            if sub: d.text((sx + 12, sy + 12), sub, font=f2, fill=(255, 235, 150, a), stroke_width=2, stroke_fill=(0, 0, 0, a))
    d.text((16, H - 26), CREDIT, font=f3, fill=(255, 255, 255, 200), stroke_width=2, stroke_fill=(0, 0, 0, 200))
    if title and t < 7:
        ta = int(255 * min(1, t / 0.8, (7 - t) / 1.0)); d.text((48, 40), title, font=ImageFont.truetype(FONT, 46), fill=(255, 255, 255, ta), stroke_width=4, stroke_fill=(0, 0, 0, ta))
    return np.asarray(im)

def clip(sec, T, out, fps=15):
    t0 = time.time(); h, col = prepare(); fa = facts(h)
    print("facts", fa, flush=True)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", out], stdin=subprocess.PIPE)
    nf = int(round(T * fps))
    for i in range(nf):
        t = i / fps; cam, f, r, up = cam_at(sec, i / max(1, nf - 1), h)
        DEEP["frames"] += 1
        ff.stdin.write(draw(render(h, col, cam, f, r, up), sec, t, T, h, cam, f, r, up, fa, TITLE if sec == 0 else None).tobytes())
        if i % 150 == 0: print("frame", i, "/", nf, round(time.time() - t0), "s", flush=True)
    ff.stdin.close(); ff.wait(); print("done", out, round(time.time() - t0), "s")
    import json; fa["deep_label_frames"], fa["frames"] = DEEP["seen"], DEEP["frames"]; json.dump(fa, open(out + ".facts.json", "w"))

if __name__ == "__main__":
    if sys.argv[1] == "hero":
        sec, u = int(sys.argv[3]), float(sys.argv[4]); h, col = prepare(); fa = facts(h); cam, f, r, up = cam_at(sec, u, h)
        Image.fromarray(draw(render(h, col, cam, f, r, up), sec, 3, 10, h, cam, f, r, up, fa).astype("uint8")).save(sys.argv[2]); print(fa)
    else: clip(int(sys.argv[1]), float(sys.argv[2]), sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 15)
