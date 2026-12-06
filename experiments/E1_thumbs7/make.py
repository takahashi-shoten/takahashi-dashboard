"""E1 サムネ v7: 含みを持たせた3パーツの文言、文字が画面の約45%以上、パーツごとに大きさ・色・書体が違う、顔は右端で目と口を出す。
Usage: python make.py BASE_B2 OUT_DIR"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
W, H = 1280, 720
SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
Y, WH, RD, BK = (255, 225, 0), (255, 255, 255), (235, 20, 20), (0, 0, 0)


def F(px, serif=False):
    return ImageFont.truetype(SERIF if serif else SANS, px, index=0)


def base(path, dx=170):
    im = Image.open(path).convert("RGB").resize((W, H))
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.25)).enhance(1.2)
    can = Image.new("RGB", (W, H), (25, 8, 4)); can.paste(im.crop((0, 0, W - dx, H)), (dx, 0))
    sh = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(sh)
    for x in range(W): sd.line((x, 0, x, H), fill=int(170 * max(0, 1 - x / (W * 0.7))))
    return Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), can, sh.filter(ImageFilter.GaussianBlur(14)))


def glyph(im, x, base_y, ch, px, serif, grad, inner=None, inner_w=0, outer_w=10, glow=None):
    """one character, baseline-aligned at base_y, left at x. returns advance."""
    f = F(px, serif)
    adv = int(f.getlength(ch))
    def layer(fn):
        l = Image.new("RGBA", (W, H), (0, 0, 0, 0)); fn(ImageDraw.Draw(l)); return l
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if glow:
        g = layer(lambda d: d.text((x, base_y), ch, font=f, anchor="ls", fill=glow + (255,), stroke_width=outer_w + inner_w + 6, stroke_fill=glow + (255,)))
        L = Image.alpha_composite(L, g.filter(ImageFilter.GaussianBlur(12)))
    s = layer(lambda d: d.text((x + 7, base_y + 9), ch, font=f, anchor="ls", fill=(0, 0, 0, 210), stroke_width=outer_w + inner_w, stroke_fill=(0, 0, 0, 210)))
    L = Image.alpha_composite(L, s.filter(ImageFilter.GaussianBlur(3)))
    def o(d):
        d.text((x, base_y), ch, font=f, anchor="ls", fill=BK + (255,), stroke_width=outer_w + inner_w, stroke_fill=BK + (255,))
        if inner_w: d.text((x, base_y), ch, font=f, anchor="ls", fill=inner + (255,), stroke_width=inner_w, stroke_fill=inner + (255,))
    L = Image.alpha_composite(L, layer(o))
    mask = Image.new("L", (W, H), 0); ImageDraw.Draw(mask).text((x, base_y), ch, font=f, anchor="ls", fill=255)
    top, bot = grad; arr = np.zeros((H, W, 3), float)
    y0, y1 = base_y - px, base_y
    col = np.clip((np.arange(H) - y0) / max(1, y1 - y0), 0, 1)[:, None]
    for c in range(3): arr[..., c] = top[c] * (1 - col) + bot[c] * col
    fill = Image.fromarray(arr.astype(np.uint8), "RGB").convert("RGBA"); fill.putalpha(mask)
    L = Image.alpha_composite(L, fill)
    im.paste(L, (0, 0), L)
    return adv


def run(im, x, base_y, segs, serif, grad, **kw):
    """segs: [(text, px)] drawn left→right on one baseline; small particles get small px."""
    for t, px in segs:
        for ch in t:
            x += glyph(im, x, base_y, ch, px, serif, grad, **kw) - 2
    return x


def band(im, x, y, text, px, w=None):
    d = ImageDraw.Draw(im); f = F(px, True); tw = int(d.textlength(text, font=f)) + 44
    d.rectangle((x, y, x + tw, y + px + 28), fill=Y, outline=BK, width=5)
    d.text((x + 22, y + 10 + px * 0.86), text, font=f, anchor="ls", fill=BK)
    return y + px + 28


WHITE = ((255, 255, 255), (235, 225, 205)); REDG = ((255, 90, 60), (195, 0, 0))


def v1(im):
    y = band(im, 22, 16, "本能寺の最期", 80)
    b2 = y + 6 + 140
    run(im, 24, b2, [("敦盛", 140), ("も", 90), ("障子", 140), ("も", 90)], True, WHITE, outer_w=12, glow=(255, 220, 160))
    b3 = b2 + 10 + 222
    run(im, 20, b3, [("記録", 222), ("に", 126)], False, REDG, inner=WH, inner_w=7, outer_w=9, glow=(255, 120, 0))
    run(im, 20, b3 + 8 + 166, [("ない", 166), ("?", 166)], False, REDG, inner=WH, inner_w=7, outer_w=9, glow=(255, 120, 0))


def v2(im):
    y = band(im, 22, 16, "信長の最期の言葉", 78)
    run(im, 24, y + 8 + 175, [("是非", 175), ("に", 100), ("及", 175), ("ばず", 100)], True, WHITE, outer_w=12, glow=(255, 220, 160))
    run(im, 14, y + 8 + 175 + 22 + 275, [("その", 120), ("意味", 275), ("は?", 120)], False, REDG, inner=WH, inner_w=7, outer_w=9, glow=(255, 120, 0))


def v3(im):
    y = band(im, 22, 16, "4つの史料で", 84)
    run(im, 24, y + 8 + 135, [("本能寺", 135), ("の", 80), ("最期", 135), ("は", 80)], True, WHITE, outer_w=12, glow=(255, 220, 160))
    run(im, 20, y + 8 + 135 + 10 + 112, [("どこまで", 112)], False, ((255, 235, 60), (255, 200, 0)), inner=None, outer_w=10, glow=(255, 160, 0))
    run(im, 20, y + 8 + 135 + 10 + 112 + 10 + 272, [("本当", 272), ("?", 272)], False, REDG, inner=WH, inner_w=7, outer_w=9, glow=(255, 120, 0))


def main(base_path, out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    for k, fn in {"t1": v1, "t2": v2, "t3": v3}.items():
        im = base(base_path); fn(im); im.save(out / f"thumb_{k}.png")
        im.resize((168, 95), Image.LANCZOS).save(out / f"thumb_{k}_168.png")
    sh = Image.new("RGB", (168 * 3 + 40, 115), (30, 30, 30)); x = 10
    for k in ("t1", "t2", "t3"):
        sh.paste(Image.open(out / f"thumb_{k}_168.png"), (x, 10)); x += 178
    sh.save(out / "sheet_168.png"); sh.resize((sh.width * 3, sh.height * 3), Image.NEAREST).save(out / "sheet_168_x3.png")


if __name__ == "__main__":
    main(*sys.argv[1:3])
