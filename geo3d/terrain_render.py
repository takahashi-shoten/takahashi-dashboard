"""3D terrain animation prototype: AWS Terrain Tiles (Terrarium) -> numpy point-splat renderer -> FFmpeg.
Data: Mapzen/AWS Open Data Terrain Tiles (SRTM/GMTED/etc. composite; attribution required, see docs/research/geo3d_terrain_data_licenses.md).
Usage: python geo3d/terrain_render.py OUT.mp4 [seconds] [fps]"""
import io, math, os, subprocess, sys, time, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFont

Z, X0, Y0, N = 11, 1811, 807, 4          # 4x4 tiles around Mt Fuji
W, H = 1280, 720
CACHE = os.environ.get("TILE_CACHE", "/tmp/geo3d_tiles")
FONT = "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf"

def tile(z, x, y):
    p = f"{CACHE}/{z}_{x}_{y}.png"
    if not os.path.exists(p):
        os.makedirs(CACHE, exist_ok=True)
        with urllib.request.urlopen(f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png", timeout=30) as r:
            open(p, "wb").write(r.read())
    a = np.asarray(Image.open(p).convert("RGB")).astype(np.float64)
    return a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768

def dem():
    rows = [np.hstack([tile(Z, X0 + i, Y0 + j) for i in range(N)]) for j in range(N)]
    return np.vstack(rows)

def shade(h, mpp, az=315, alt=35):
    gy, gx = np.gradient(h, mpp)
    slope = np.pi / 2 - np.arctan(np.hypot(gx, gy))
    asp = np.arctan2(-gx, gy)
    a, l = np.radians(360 - az + 90), np.radians(alt)
    return np.clip(np.sin(l) * np.sin(slope) + np.cos(l) * np.cos(slope) * np.cos(a - asp), 0, 1)

RAMP = [(0, (40, 90, 140)), (1, (70, 120, 70)), (300, (110, 150, 80)), (900, (160, 150, 100)),
        (1800, (140, 120, 100)), (2800, (170, 165, 160)), (3400, (250, 250, 252)), (4000, (255, 255, 255))]
def colour(h):
    xs = [r[0] for r in RAMP]
    return np.stack([np.interp(h, xs, [r[1][c] for r in RAMP]) for c in range(3)], -1)

LABELS = [("富士山", 35.3606, 138.7274), ("駿河湾", 35.0500, 138.6800), ("箱根", 35.2330, 139.0230)]

def ll_to_xy(lat, lon, mpp, n):
    tx = (lon + 180) / 360 * 2 ** Z
    ty = (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * 2 ** Z
    return ((tx - X0) * 256 - n / 2) * mpp, (n / 2 - (ty - Y0) * 256) * mpp, (tx - X0) * 256, (ty - Y0) * 256

def camera(t, T):
    cx, cy = 0.0 + 6000, -4000
    u = t / T
    ang = np.radians(200 + 160 * u)
    R = 90000 - 55000 * np.sin(np.pi * u) ** 0.8
    cam_h = 9000 + 15000 * (1 - np.sin(np.pi * u))
    cam = np.array([cx + R * np.cos(ang), cy + R * np.sin(ang), cam_h])
    f = np.array([cx, cy, 1500.0]) - cam; f /= np.linalg.norm(f)
    r = np.cross(f, [0, 0, 1.0]); r /= np.linalg.norm(r)
    return cam, f, r, np.cross(r, f)

FOC = 0.9 * W / (2 * math.tan(math.radians(25)))

def labels(img_pil, h, mpp, t, T, exag=1.8, alpha=255):
    n = h.shape[0]
    cam, f, r, up = camera(t, T)
    d = ImageDraw.Draw(img_pil, "RGBA"); font = ImageFont.truetype(FONT, 26)
    for name, lat, lon in LABELS:
        x, y, px, py = ll_to_xy(lat, lon, mpp, n)
        if not (0 <= px < n and 0 <= py < n): continue
        z = h[int(py), int(px)] * exag + 600
        p = np.array([x, y, z]) - cam; zc = p @ f
        if zc < 2000: continue
        sx, sy = W / 2 + FOC * (p @ r) / zc, H / 2 - FOC * (p @ up) / zc
        if 20 < sx < W - 150 and 20 < sy < H - 170:
            d.ellipse([sx - 5, sy - 5, sx + 5, sy + 5], fill=(255, 255, 255, alpha), outline=(0, 0, 0, alpha))
            d.text((sx + 10, sy - 16), name, font=font, fill=(255, 255, 255, alpha), stroke_width=3, stroke_fill=(0, 0, 0, alpha))

def render(h, col, mpp, t, T, exag=1.8):
    n = h.shape[0]
    gx = (np.arange(n) - n / 2) * mpp
    X, Y = np.meshgrid(gx, gx[::-1])
    cam, f, r, up = camera(t, T)
    cx, cy = 0.0 + 6000, -4000
    u = t / T
    P = np.stack([X - cam[0], Y - cam[1], h * exag - cam[2]], -1).reshape(-1, 3)
    zc = P @ f
    ok = zc > 500
    foc = FOC
    sx = (W / 2 + foc * (P @ r) / np.where(ok, zc, 1)).astype(np.int32)
    sy = (H / 2 - foc * (P @ up) / np.where(ok, zc, 1)).astype(np.int32)
    sel = ok & (sx >= 0) & (sx < W - 1) & (sy >= 0) & (sy < H - 1)
    zc, sx, sy = zc[sel], sx[sel], sy[sel]
    c = col.reshape(-1, 3)[sel]
    fog = np.clip((zc - 40000) / 140000, 0, 0.85)[:, None]
    c = c * (1 - fog) + np.array([200, 215, 235]) * fog
    # depth-adaptive splat: footprint of one grid cell on screen = 62m*foc/zc pixels
    k = np.clip(np.ceil(mpp * foc / zc * 1.1).astype(np.int32), 1, 9)
    idx = np.repeat(np.arange(len(zc)), k * k)
    start = np.cumsum(k * k) - k * k
    loc = np.arange(len(idx)) - np.repeat(start, k * k)
    kk = k[idx]
    ox, oy = loc % kk - kk // 2, loc // kk - kk // 2
    px, py = np.clip(sx[idx] + ox, 0, W - 1), np.clip(sy[idx] + oy, 0, H - 1)
    order = np.argsort(-zc[idx], kind="stable")
    img = np.empty((H, W, 3), np.float64)
    gy = np.linspace(0, 1, H)[:, None, None]
    img[:] = np.array([120, 160, 215]) * (1 - gy) + np.array([215, 228, 240]) * gy
    img[py[order], px[order]] = c[idx[order]]
    return img

def overlay(img, t, T, h=None, mpp=None):
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    if h is not None: labels(im, h, mpp, t, T, alpha=int(255 * min(1, t / 2, (T - t) / 1.5)))
    d = ImageDraw.Draw(im, "RGBA")
    big, small = ImageFont.truetype(FONT, 54), ImageFont.truetype(FONT, 22)
    a = int(255 * min(1, t / 1.5, (T - t) / 1.5))
    d.rectangle([0, H - 150, W, H], fill=(0, 0, 0, int(110 * a / 255)))
    d.text((48, H - 130), "富士山 ― 標高3,776mを3Dで見る", font=big, fill=(255, 255, 255, a))
    d.text((48, H - 52), "標高データ: AWS Terrain Tiles (SRTM等) ・ 地形を縦1.8倍に強調 ・ 試作映像(非公開)", font=small, fill=(230, 230, 230, a))
    return np.asarray(im)

def taper(h, col, m=110):
    n = h.shape[0]
    d = np.minimum.reduce(np.meshgrid(np.minimum(np.arange(n), n - 1 - np.arange(n)), np.minimum(np.arange(n), n - 1 - np.arange(n))))
    w = np.clip(d / m, 0, 1); w = w * w * (3 - 2 * w)
    return h * w, col * w[..., None] + np.array([200, 215, 235]) * (1 - w[..., None])

def main(out, T=30, fps=24):
    t0 = time.time()
    h = dem()
    mpp = 156543.03392 * math.cos(math.radians(35.36)) / 2 ** Z
    h = np.maximum(h, 0)
    col = colour(h) * (0.45 + 0.75 * shade(h, mpp))[..., None]
    h, col = taper(h, col)
    print("dem", h.shape, "max", h.max(), "mpp", round(mpp, 1), "load s", round(time.time() - t0, 1), flush=True)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps),
                           "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", out], stdin=subprocess.PIPE)
    nf = int(T * fps)
    for i in range(nf):
        t = i / fps
        ff.stdin.write(overlay(render(h, col, mpp, t, T), t, T, h, mpp).tobytes())
        if i % 48 == 0: print("frame", i, "/", nf, round(time.time() - t0, 1), "s", flush=True)
    ff.stdin.close(); ff.wait()
    print("done", out, "total s", round(time.time() - t0, 1))

if __name__ == "__main__":
    main(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 30, int(sys.argv[3]) if len(sys.argv) > 3 else 24)
