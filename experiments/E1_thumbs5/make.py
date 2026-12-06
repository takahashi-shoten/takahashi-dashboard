"""E1 サムネ v5(文字が画面の大半・3段階の見出し)。背景・顔は experiments 上の前版画像 base_b2.png(branch claude/youtube-e1-thumbs)を再利用。"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1280, 720
SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
Y, WH, RD = (255, 225, 0), (255, 255, 255), (235, 20, 20)
F = lambda px: ImageFont.truetype(SANS, px, index=0)


def put(d, xy, t, px, fill, sw, edge=None):
    f = F(px)
    if edge:
        d.text(xy, t, font=f, fill=edge, stroke_width=sw + 9, stroke_fill=(0, 0, 0)); d.text(xy, t, font=f, fill=fill, stroke_width=sw, stroke_fill=edge)
    else:
        d.text(xy, t, font=f, fill=fill, stroke_width=sw, stroke_fill=(0, 0, 0))


def shade(im, left=True, bottom=True):
    sh = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(sh)
    if left:
        for x in range(W): sd.line((x, 0, x, H), fill=int(190 * max(0, 1 - x / (W * 0.66))))
    if bottom:
        for y in range(H): sd.line((0, y, W, y), fill=max(0, int(215 * max(0, (y - H * 0.5) / (H * 0.5)))))
    return Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, sh.filter(ImageFilter.GaussianBlur(12)))


def ink_h(px, t, sw):
    b = F(px).getbbox(t, stroke_width=sw)
    return b[1], b[3]


def put_ink(d, x, ytop, t, px, fill, sw, edge=None):
    top, bot = ink_h(px, t, sw + (9 if edge else 0))
    put(d, (x, ytop - top), t, px, fill, sw, edge)
    return ytop + (bot - top)


def layout_stack(im, main_color, sizes=(70, 140, 280)):
    """左側に縦積み: 小(黄)/中(白)/特大(主見出し・2行)。顔は右へ寄せた画像(目と口は隠さない)。特大は画面下端に収まるよう縮める。"""
    d = ImageDraw.Draw(im)
    s, m, h = sizes
    edge = WH if main_color == RD else None
    gap, margin = 8, 8
    while True:
        tot = margin + sum(ink_h(px, t, sw)[1] - ink_h(px, t, sw)[0] for px, t, sw in ((s, "本能寺", 8), (m, "敦盛も障子も", 10))) + 2 * gap \
            + 2 * (ink_h(h, "記録に", 18)[1] - ink_h(h, "記録に", 18)[0]) + gap
        if tot <= H - 6 or h < 100:
            break
        h -= 2
    y = margin
    y = put_ink(d, 26, y, "本能寺", s, Y, 8) + gap
    y = put_ink(d, 26, y, "敦盛も障子も", m, WH, 10) + gap
    y = put_ink(d, 22, y, "記録に", h, main_color, 10, edge) + gap
    put_ink(d, 22, y, "ない?", h, main_color, 10, edge)
    return h


def shifted(base, dx=110):
    src = Image.open(base).convert("RGB").resize((W, H))
    can = Image.new("RGB", (W, H), (8, 4, 4))
    can.paste(src.crop((0, 0, W - dx, H)), (dx, 0))
    return can


def make(base, out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    spec = {"g1": (RD, (70, 140, 280)), "g2": (WH, (70, 140, 280)), "g3": (RD, (110, 160, 230))}
    for k, (col, sz) in spec.items():
        im = shade(shifted(base), True, True)
        layout_stack(im, col, sz)
        im.save(out / f"thumb_{k}.png")
        im.resize((168, 95), Image.LANCZOS).save(out / f"thumb_{k}_168.png")
    sh = Image.new("RGB", (168 * 3 + 40, 115), (30, 30, 30)); x = 10
    for k in spec:
        sh.paste(Image.open(out / f"thumb_{k}_168.png"), (x, 10)); x += 178
    sh.save(out / "sheet_168.png"); sh.resize((sh.width * 3, sh.height * 3), Image.NEAREST).save(out / "sheet_168_x3.png")


if __name__ == "__main__":
    make(sys.argv[1], sys.argv[2])
