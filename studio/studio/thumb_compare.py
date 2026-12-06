"""G1など自作サムネと、信長・本能寺・光秀系の hit サムネを同じ大きさで並べた比較画像を作る。公開サムネは side ブランチにだけ出す。
Usage: python -m studio.thumb_compare LIST_CSV OUT_DIR LABEL=PATH [...]"""
import csv
import io
import sys
from pathlib import Path

import requests
from PIL import Image, ImageDraw, ImageFont

from . import thumb_bulk

FONT = thumb_bulk.FONT


def grid(items, path, cols, cw, ch, fs):
    rows = (len(items) + cols - 1) // cols
    sh = Image.new("RGB", (cols * (cw + 8) + 8, rows * (ch + 8) + 8), (25, 25, 25)); d = ImageDraw.Draw(sh)
    f = ImageFont.truetype(FONT, fs, index=0)
    for i, (im, lab) in enumerate(items):
        x, y = 8 + (i % cols) * (cw + 8), 8 + (i // cols) * (ch + 8)
        sh.paste(im.resize((cw, ch), Image.LANCZOS), (x, y))
        d.rectangle((x, y, x + int(cw * 0.5), y + fs + 6), fill=(0, 0, 0)); d.text((x + 3, y + 1), lab, font=f, fill=(255, 255, 0) if lab.startswith("自作") else (255, 255, 255))
    sh.save(path, "JPEG", quality=90)


def main(argv=None):
    argv = argv or sys.argv[1:]
    out = Path(argv[1]); out.mkdir(parents=True, exist_ok=True)
    sess = requests.Session(); sess.headers["User-Agent"] = "thumb-study/0.1"
    own = [(Image.open(p.split("=", 1)[1]).convert("RGB"), "自作 " + p.split("=", 1)[0]) for p in argv[2:]]
    hits = []
    for r in csv.DictReader(open(argv[0], encoding="utf-8")):
        im = thumb_bulk.fetch(r["video_id"], sess)
        if im:
            hits.append((im, f"{int(r['views']) // 1000}k {r['title'][:14]}"))
            im.save(out / f"hit_{r['video_id']}.jpg", quality=90)
    items = own[:1] + hits
    grid(items, out / "compare_large.jpg", 3, 640, 360, 24)
    grid(own + hits, out / "compare_168.jpg", 6, 168, 95, 11)
    for i, (im, lab) in enumerate(own):
        grid([own[i]] + hits[:2], out / f"pair_{i}.jpg", 3, 640, 360, 24)
    print(len(hits), "hits")
    return 0


if __name__ == "__main__":
    sys.exit(main())
