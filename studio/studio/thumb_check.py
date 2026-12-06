"""提出前の自動チェック: サムネ画像を hit 分布(experiments/thumbs/hit_distribution.json、研究DBの歴史・戦国長尺の画素実測)に照らす。
Usage: python -m studio.thumb_check IMAGE [IMAGE ...]   各指標が hit 全体の p25 以上ならOK(『文字が小さい』を防ぐ)。p25未満=不合格、p25〜p50=注意、p50以上=良。"""
import json
import sys
from pathlib import Path

from PIL import Image

from . import thumb_bulk

DIST = Path(__file__).resolve().parents[2] / "experiments" / "thumbs" / "hit_distribution.json"
KEYS = [("text_occ_pct", "文字+縁取り占有%"), ("text_bbox_pct", "文字枠面積%"), ("text_ink_pct", "文字インク%"), ("main_h_pct", "最大行の高さ%"), ("main_w_pct", "最大行の横幅%"), ("n_lines", "行数")]


def check(path):
    dist = json.loads(DIST.read_text(encoding="utf-8"))
    r = thumb_bulk.auto_features(Image.open(path).convert("RGB"))
    out, ok = [], True
    for k, name in KEYS:
        p25, p50, p75, p90 = dist[k]["hit"]
        v = r.get(k)
        lvl = "不合格" if v is None or v < p25 else "注意" if v < p50 else "良" if v <= p90 else "上限超"
        ok &= lvl != "不合格"
        out.append((name, v, f"p25={p25:.1f} p50={p50:.1f} p75={p75:.1f} p90={p90:.1f}", lvl))
    return ok, out, r


if __name__ == "__main__":
    for p in sys.argv[1:]:
        ok, rows, r = check(p)
        print(p, "合格" if ok else "不合格")
        for n, v, d, l in rows:
            print(f"  {n}: {v} ({d}) {l}")
