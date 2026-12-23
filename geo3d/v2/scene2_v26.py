"""G1 v2.6: storyboarded renderer. First part (before 'データを3Dで見てみましょう') = distinct 2D map pictures (>=4.4 s each, no re-use), then a one-cut 2D->3D reveal
(vertical exaggeration 0 -> 1.0 rising, hillshade fading in, camera swinging from top-down to oblique), then 1.0 -> 1.8x, then 3D cuts that never repeat a (setup, variant, style).
Usage: scene2_v26.py chunk|frame TIMING SCRIPT ...   (same as scene2.py) ; scene2_v26.py board TIMING OUT.md  writes the storyboard + reuse self-check."""
import json, math, os, subprocess, sys, time
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene2 as m
W, H, S = m.W, m.H, m.S
FUJI, DEEP_LL = m.FUJI, (34.5507, 138.6083)
class World3(m.World):
    def __init__(self):
        super().__init__(); h = self.hraw; gy, gx = np.gradient(h, m.MPP); gm = np.hypot(gx, gy); sh = m.shade(h); hyp = m.colour(h).astype(np.float32)
        self.col_shaded = self.col.astype(np.float32); self.col_hypso = np.clip(hyp * 0.92 + 28, 0, 255).astype(np.float32)
        self.col_hill = (np.clip(30 + 215 * sh, 0, 255)[..., None] * np.ones(3)).astype(np.float32)
        sl = np.degrees(np.arctan(gm)); R = [(0, (40, 110, 170)), (4, (110, 185, 130)), (12, (240, 225, 100)), (25, (235, 130, 55)), (40, (185, 40, 40))]
        xs = [r[0] for r in R]; self.col_slope = (np.stack([np.interp(sl, xs, [r[1][c] for r in R]) for c in range(3)], -1) * (0.75 + 0.25 * sh)[..., None]).astype(np.float32)
        tol = 0.75 * gm * m.MPP + 1.2; iv = 250.0; d1 = np.abs(h - np.round(h / iv) * iv) < tol; d4 = np.abs(h - np.round(h / 1000) * 1000) < tol * 1.9
        c = self.col_hypso * (0.85 + 0.15 * sh)[..., None]; c[d1] *= 0.55; c[d4] *= 0.25; self.col_contour = c.astype(np.float32)
        sea = (h < 0)[..., None]; self.col_bath = np.where(sea, self.col_hypso, (175 * (0.65 + 0.35 * sh))[..., None] * np.ones(3)).astype(np.float32)
        self.col_land = np.where(sea, np.array([128, 134, 142], np.float32), self.col_hypso * (0.8 + 0.2 * sh)[..., None]).astype(np.float32)
m.World = World3
m.VARIANTS = list(m.VARIANTS) + [(15, 1.25), (-15, 0.7), (55, 0.9), (-55, 1.1)]   # 9 camera variants x 8 set-ups = 72 distinct 3D pictures (>= the ~50 3D cuts)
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
class Scene3(m.Scene):
    def __init__(self, timing, script):
        super().__init__(timing, script); w = self.w; self.t_rev = at(timing, "実際の地形データを3D"); self.t_rev_end = at(timing, "アメリカ地質調査所")
        self.t_exag = at(timing, "高低差を明確にするため"); self.t_exag_end = at(timing, "富士山の山頂から南へ")
        B = board(timing); segs = []
        for i, (name, t0, style, c, wd, pan, ov) in enumerate(B):
            t1 = B[i + 1][1] if i + 1 < len(B) else self.t_rev
            segs.append(dict(t0=t0, t1=t1, sec=0 if t0 < timing["sections"][1]["start"] else 1, setup=("chart" if style == "chart" else "2d"), name=name, style=style, center=c, wd=wd, pan=pan, ov=ov, var=(0, 1.0)))
        segs.append(dict(t0=self.t_rev, t1=self.t_exag, sec=2, setup="reveal", name="M", style="reveal", var=(0, 1.0)))
        self.segs = segs + self.rest_cuts(timing, self.t_exag)
        self.col_cache = {}
    def rest_cuts(self, timing, t_start):
        """3D cuts after the reveal: min length by section, never re-using (setup, variant) or the same (setup, style)."""
        rng = np.random.default_rng(26); out = []; used = set(); used_style = set()
        pats = {2: [4.6, 4.4, 4.2, 4.4], 3: [3.8, 4.0, 3.6, 3.8, 4.0], 4: [4.4, 4.6], 6: [4.6, 5.0, 4.6]}
        styles = {2: ["shaded", "contour", "shaded", "slope"], 3: ["shaded", "slope", "shaded", "contour", "shaded"], 4: ["shaded", "hill", "shaded"], 6: ["shaded", "contour", "shaded", "hill"]}
        for si, sec in enumerate(timing["sections"]):
            if si in (0, 1): continue
            t0, t1 = sec["start"], sec["start"] + sec["duration"]
            if si == 5: out.append(dict(t0=t0, t1=t1, sec=5, setup="climax", style="shaded", var=(0, 1.0))); continue
            t = max(t0, t_start); k = 0; sts = [x["start"] for x in sec["sentences"]]
            while t < t1 - 0.4:
                te = t + pats[si][k % len(pats[si])] * float(rng.uniform(0.95, 1.08)); near = [x for x in sts if abs(x - te) < 0.8 and x > t + 3.6]
                if near: te = near[0]
                if t1 - te < 3.6: te = t1
                te = min(te, t1); stl = styles[si][k % len(styles[si])]
                pool = list(m.ORDER[si]) + [x for x in m.SETUPS if x not in m.ORDER[si]]
                cand = [(n, v) for n in pool for v in m.VARIANTS if (n, v) not in used and (n, stl) not in used_style] or [(n, v) for n in pool for v in m.VARIANTS if (n, v) not in used] or [(n, v) for n in pool for v in m.VARIANTS]
                n, v = cand[0]
                used.add((n, v)); used_style.add((n, stl)); out.append(dict(t0=t, t1=te, sec=si, setup=n, var=v, style=stl)); t = te; k += 1
        return out
    def colour_for(self, style):
        w = self.w; return {"shaded": w.col_shaded, "hypso": w.col_hypso, "hill": w.col_hill, "slope": w.col_slope, "contour": w.col_contour, "bath": w.col_bath, "land": w.col_land}[style]
    def exag_at(self, t):
        if t < self.t_rev: return 0.0
        if t < self.t_exag: return 1.0 * sm(ease((t - (self.t_rev + 0.1)) / 2.4))
        return 1.0 + 0.8 * sm(ease((t - self.t_exag - 0.5) / 3.2))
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
def render_frame(sc, t):
    seg = sc.seg_at(t); w = sc.w
    if seg["setup"] == "chart": return chart_frame(sc, t, seg)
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
    img, z, foc = m.render_points(w, col, cam, f, r, up); out = m.overlays(sc, img, z, t, seg, cam, f, r, up, foc, p)
    if sc.t_exag <= t < sc.t_exag + 7.5:
        im = Image.fromarray(out).convert("RGBA"); lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); d.rectangle([W - 560 * S, 110 * S, W - 60 * S, 200 * S], fill=(0, 0, 0, 130))
        d.text((W - 530 * S, 122 * S), f"縦方向 ×{m.EXAG:.1f}", font=m.ImageFont.truetype(m.FONT, int(54 * S)), fill=(255, 235, 120, 255), stroke_width=3, stroke_fill=(0, 0, 0, 255)); out = np.asarray(Image.alpha_composite(im, lay).convert("RGB"))
    return out
def storyboard(sc, out):
    rows = ["# G1 v2.6 絵コンテ(自動生成)と使い回し自己点検", "| # | 開始(秒) | 長さ | 種類 | 絵(地図/アングル/表示) | 備考 |", "|---|---|---|---|---|---|"]; seen = {}; dup = []
    for i, s in enumerate(sc.segs):
        key = (s["setup"], s.get("name"), s.get("style"), tuple(s.get("center") or ()), tuple(s.get("var") or ()))
        pic = f"{s['setup']} / {s.get('name', '')} / 表示={s.get('style')} / 変種={s.get('var')}" + (f" / 中心={s.get('center')} 幅{s['wd'][0]}→{s['wd'][1]}km" if s.get("center") else "")
        k2 = (s["setup"], s.get("style"), s.get("center"), s.get("var")) if s["setup"] != "climax" else None
        if k2 and k2 in seen: dup.append((i, seen[k2]))
        if k2: seen[k2] = i
        rows.append(f"| {i} | {s['t0']:.1f} | {s['t1'] - s['t0']:.1f} | {'2D地図' if s['setup'] == '2d' else ('グラフ' if s['setup'] == 'chart' else ('2D→3D' if s['setup'] == 'reveal' else ('山場' if s['setup'] == 'climax' else '3D')))} | {pic} | |")
    d2 = [x["t1"] - x["t0"] for x in sc.segs if x["sec"] in (0, 1) or x["t0"] < sc.t_rev]; rows += ["", f"- 使い回し点検: 同一(種類,表示,中心,変種)の再登場 = **{len(dup)}件** {dup}", f"- 前半(3D移行前)のカット数 {len(d2)}、最短 {min(d2):.1f}秒、平均 {sum(d2) / len(d2):.1f}秒", f"- 3D移行: {sc.t_rev:.1f}秒(『3Dで見てみましょう』)、縦方向1.0→1.8倍: {sc.t_exag:.1f}秒〜"]
    open(out, "w", encoding="utf-8").write("\n".join(rows) + "\n"); return dup
def main():
    mode = sys.argv[1]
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
