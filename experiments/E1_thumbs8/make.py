"""E1 サムネ v8: T3の構成(黄の帯/白・明朝の核/赤・ゴシックの結び)で、結びの文言をオーナー案に差し替えた3案(A/B/C)。
Usage: python make.py BASE_B2 OUT_DIR   (v7 の make.py の関数を再利用)"""
import importlib.util
import sys
from pathlib import Path
from PIL import Image

spec = importlib.util.spec_from_file_location("v7", str(Path(__file__).resolve().parents[1] / "E1_thumbs7" / "make.py"))
v7 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v7)
REDG, WHITE = v7.REDG, v7.WHITE
RG = dict(inner=v7.WH, inner_w=7, outer_w=9, glow=(255, 120, 0))


def head(im):
    y = v7.band(im, 22, 16, "信長の最期⁉", 84)
    b2 = y + 8 + 140
    v7.run(im, 24, b2, [("どこまでが", 56), ("真実", 140), ("なのか", 56), ("⁉", 84)], True, WHITE, outer_w=12, glow=(255, 220, 160))
    return b2


def A(im):
    b2 = head(im)
    b3 = b2 + 12 + 190
    v7.run(im, 20, b3, [("史料", 190), ("が", 96), ("語らない", 92)], False, REDG, **RG)
    v7.run(im, 20, b3 + 10 + 170, [("部分", 170), ("とは⁉", 120)], False, REDG, **RG)


def B(im):
    b2 = head(im)
    b3 = b2 + 12 + 112
    v7.run(im, 20, b3, [("4つの史料、", 78), ("食い違い", 118), ("の", 78)], False, ((255, 235, 60), (255, 200, 0)), outer_w=10, glow=(255, 160, 0))
    v7.run(im, 20, b3 + 10 + 280, [("正体", 280), ("とは⁉", 200)], False, REDG, **RG)


def C(im):
    b2 = head(im)
    b3 = b2 + 12 + 104
    v7.run(im, 20, b3, [("語られなかった", 104)], False, ((255, 235, 60), (255, 200, 0)), outer_w=10, glow=(255, 160, 0))
    v7.run(im, 20, b3 + 10 + 282, [("史実", 282), ("とは⁉", 205)], False, REDG, **RG)


def main(base, out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    for k, fn in {"a": A, "b": B, "c": C}.items():
        im = v7.base(base); fn(im); im.save(out / f"thumb_{k}.png")
        im.resize((168, 95), Image.LANCZOS).save(out / f"thumb_{k}_168.png")
    sh = Image.new("RGB", (1280 * 3 // 3 + 0, 0 + 1), (0, 0, 0))
    big = Image.new("RGB", (640 * 3 + 40, 360 + 20), (30, 30, 30)); x = 10
    for k in "abc":
        big.paste(Image.open(out / f"thumb_{k}.png").resize((640, 360), Image.LANCZOS), (x, 10)); x += 650
    big.save(out / "side_by_side.png")
    s = Image.new("RGB", (168 * 3 + 40, 115), (30, 30, 30)); x = 10
    for k in "abc":
        s.paste(Image.open(out / f"thumb_{k}_168.png"), (x, 10)); x += 178
    s.save(out / "sheet_168.png"); s.resize((s.width * 3, s.height * 3), Image.NEAREST).save(out / "sheet_168_x3.png")


if __name__ == "__main__":
    main(*sys.argv[1:3])
