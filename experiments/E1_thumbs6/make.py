"""E1 サムネ v6: 信長系hitとの横並び比較で見えた差(文字の質感・ラベル帯・明るさ/彩度・飾り)を埋める。
Usage: python make.py BASE_OLD BASE_NEW OUT_DIR"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
W, H = 1280, 720
SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
F = lambda px: ImageFont.truetype(SANS, px, index=0)
Y, WH, RD, BK = (255, 225, 0), (255, 255, 255), (235, 20, 20), (0, 0, 0)


def grade(im, sat=1.35, con=1.18, bri=1.15):
    im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Contrast(im).enhance(con); return ImageEnhance.Brightness(im).enhance(bri)


def shifted(im, dx=110):
    can = Image.new("RGB", (W, H), (40, 12, 6)); can.paste(im.crop((0, 0, W - dx, H)), (dx, 0)); return can


def styled(im, xy, t, px, grad, inner=None, inner_w=0, outer_w=10, shadow=True, glow=None):
    """gradient fill + optional inner (white) outline + black outer outline + drop shadow + glow."""
    f = F(px); d0 = ImageDraw.Draw(im)
    bb = d0.textbbox(xy, t, font=f, stroke_width=outer_w + inner_w)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if glow:
        g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(g).text(xy, t, font=f, fill=glow + (255,), stroke_width=outer_w + inner_w + 6, stroke_fill=glow + (255,))
        layer = Image.alpha_composite(layer, g.filter(ImageFilter.GaussianBlur(10)))
    if shadow:
        s = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(s).text((xy[0] + 8, xy[1] + 10), t, font=f, fill=(0, 0, 0, 200), stroke_width=outer_w + inner_w, stroke_fill=(0, 0, 0, 200))
        layer = Image.alpha_composite(layer, s.filter(ImageFilter.GaussianBlur(4)))
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(o)
    od.text(xy, t, font=f, fill=BK + (255,), stroke_width=outer_w + inner_w, stroke_fill=BK + (255,))
    if inner_w:
        od.text(xy, t, font=f, fill=inner + (255,), stroke_width=inner_w, stroke_fill=inner + (255,))
    layer = Image.alpha_composite(layer, o)
    mask = Image.new("L", (W, H), 0); ImageDraw.Draw(mask).text(xy, t, font=f, fill=255)
    top, bot = grad
    ys = np.linspace(0, 1, H)[:, None, None]; arr = np.zeros((H, W, 3), float)
    y0, y1 = max(bb[1], 0), min(bb[3], H)
    for c in range(3):
        col = np.clip((np.arange(H) - y0) / max(1, y1 - y0), 0, 1)[:, None]
        arr[..., c] = (top[c] * (1 - col) + bot[c] * col)
    fill = Image.fromarray(arr.astype(np.uint8), "RGB").convert("RGBA"); fill.putalpha(mask)
    layer = Image.alpha_composite(layer, fill)
    im.paste(layer, (0, 0), layer)
    return bb


def chip(im, xy, t, px, bg, fg, pad=(18, 8)):
    d = ImageDraw.Draw(im); f = F(px); b = d.textbbox(xy, t, font=f)
    d.rectangle((b[0] - pad[0], b[1] - pad[1], b[2] + pad[0], b[3] + pad[1]), fill=bg, outline=WH, width=4)
    d.text(xy, t, font=f, fill=fg)
    return (b[0] - pad[0], b[1] - pad[1], b[2] + pad[0], b[3] + pad[1])


def shade(im):
    sh = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(sh)
    for x in range(W): sd.line((x, 0, x, H), fill=int(150 * max(0, 1 - x / (W * 0.62))))
    for y in range(H): sd.line((0, y, W, y), fill=max(0, int(120 * max(0, (y - H * 0.6) / (H * 0.4)))))
    return Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, sh.filter(ImageFilter.GaussianBlur(14)))


def compose(base, out, qmark=False):
    im = shade(base.copy())
    chip(im, (30, 22), "本能寺", 72, RD, WH)
    styled(im, (26, 118), "敦盛も障子も", 134, ((255, 255, 255), (225, 225, 225)), outer_w=11)
    styled(im, (22, 246), "記録に", 214, ((255, 90, 60), (200, 0, 0)), inner=WH, inner_w=7, outer_w=9, glow=(255, 120, 0))
    styled(im, (22, 438), "ない?", 214, ((255, 90, 60), (200, 0, 0)), inner=WH, inner_w=7, outer_w=9, glow=(255, 120, 0))
    d = ImageDraw.Draw(im)
    bar = (690, 640, 1270, 712)                                                       # yellow bar with black text (like the 'AIが○つの説を採点' bars)
    d.rectangle(bar, fill=Y, outline=BK, width=4); d.text((706, 646), "4つの史料で確かめた", font=F(52), fill=BK)
    if qmark:
        d.rounded_rectangle((1100, 20, 1260, 220), 14, fill=BK, outline=WH, width=5); d.text((1130, 22), "?", font=F(190), fill=RD)
    im.save(out)


def main(old, new, out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    bo = shifted(grade(Image.open(old).convert("RGB").resize((W, H))))
    bn = Image.open(new).convert("RGB").resize((W, H))
    spec = {"k1": (bo, False), "k2": (bn, False), "k3": (bn, True)}
    for k, (b, q) in spec.items():
        compose(b, out / f"thumb_{k}.png", q)
        Image.open(out / f"thumb_{k}.png").resize((168, 95), Image.LANCZOS).save(out / f"thumb_{k}_168.png")
    sh = Image.new("RGB", (168 * 3 + 40, 115), (30, 30, 30)); x = 10
    for k in spec:
        sh.paste(Image.open(out / f"thumb_{k}_168.png"), (x, 10)); x += 178
    sh.save(out / "sheet_168.png"); sh.resize((sh.width * 3, sh.height * 3), Image.NEAREST).save(out / "sheet_168_x3.png")


if __name__ == "__main__":
    main(*sys.argv[1:4])
