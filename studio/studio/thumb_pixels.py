"""Pixel-level thumbnail measurement of a hit/base sample (experiments/thumbs/sample.csv) + contact sheets.
Gemini vision only LOCATES text lines / face (bounding boxes, typeface description); colours, outline, areas, contrast and darkness are measured on pixels.
Public thumbnails are fetched only to measure; they are not committed (contact sheets are made for owner/parent review inside the run output branch only).
Usage: python -m studio.thumb_pixels SAMPLE_CSV OUT_DIR [LABEL=PATH ...]"""
import base64
import csv
import io
import json
import statistics as st
import sys
import time
from pathlib import Path

import numpy as np
import requests
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from . import gemini

MODEL = "gemini-3.8-flash"
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
PROMPT = """You locate text and the main face in a YouTube thumbnail. Return ONLY JSON:
{"lines":[{"text":"...","box":[ymin,xmin,ymax,xmax]}], "face_box":[ymin,xmin,ymax,xmax] or null,
 "typeface":"one of gothic_bold,gothic_regular,mincho,brush_or_handwritten,rounded,impact_latin,mixed,none",
 "look":"one Japanese sentence (max 60 chars): layout, letter colours (which line is yellow/white/red), outline, and where the text sits relative to the face/subject"}
Rules: coordinates are integers 0-1000 (fraction of image height/width x1000). One entry per VISUAL line of the main overlay text (headline text large and overlaid on the image),
tight boxes around the glyphs including the outline. Ignore tiny watermarks/logos/timestamps. If there is no overlay text, lines=[]."""

CLS = ("white", "yellow", "orange", "red", "other_sat", "black")


def fetch(vid):
    for name in ("maxresdefault", "hqdefault"):
        r = requests.get(f"https://i.ytimg.com/vi/{vid}/{name}.jpg", timeout=30)
        if r.status_code == 200 and len(r.content) > 5000:
            return Image.open(io.BytesIO(r.content)).convert("RGB")
    return None


USAGE = {"input_tokens": 0, "output_tokens": 0, "thought_tokens": 0}


def locate(img):
    buf = io.BytesIO(); img.resize((640, int(640 * img.height / img.width))).save(buf, "JPEG", quality=85)
    body = {"contents": [{"role": "user", "parts": [{"text": PROMPT}, {"inlineData": {"mimeType": "image/jpeg", "data": base64.b64encode(buf.getvalue()).decode()}}]}],
            "generationConfig": {"responseMimeType": "application/json", "temperature": 0}}
    err = ""
    for _ in range(3):
        try:
            resp = gemini.generate_content(MODEL, body, timeout=120)
            u = gemini.usage(resp)
            for k in USAGE:
                USAGE[k] += u.get(k, 0)
            return json.loads(gemini.text_of(resp))
        except Exception as e:
            err = str(e)[:150]; time.sleep(4)
    return {"error": err}


def lum(rgb):
    c = np.asarray(rgb, float) / 255.0
    c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]


def contrast(a, b):
    la, lb = float(lum(a)), float(lum(b))
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def classes(hsv):
    H, S, V = hsv[..., 0].astype(int), hsv[..., 1].astype(int), hsv[..., 2].astype(int)
    white = (V > 225) & (S < 45)
    black = V < 45
    sat = (S > 110) & (V > 120) & ~white & ~black
    yellow = sat & (V > 170) & (H >= 28) & (H <= 53)
    orange = sat & (H >= 12) & (H < 28)
    red = sat & ((H < 12) | (H > 235))
    other = sat & ~yellow & ~orange & ~red
    return {"white": white, "yellow": yellow, "orange": orange, "red": red, "other_sat": other, "black": black}


def box_px(box, w, h, pad=0.0):
    y0, x0, y1, x1 = [max(0, min(1000, v)) / 1000 for v in box]
    px, py = pad * w, pad * h
    return (max(0, int(x0 * w - px)), max(0, int(y0 * h - py)), min(w, int(x1 * w + px)), min(h, int(y1 * h + py)))


def runs_dark_next_to_fill(D, F):
    """Lengths of horizontal dark runs that touch a fill pixel (outline thickness, px)."""
    out = []
    for y in range(D.shape[0]):
        row = D[y].astype(np.int8)
        d = np.diff(np.concatenate(([0], row, [0])))
        starts, ends = np.where(d == 1)[0], np.where(d == -1)[0]
        for s, e in zip(starts, ends):
            if (s > 0 and F[y, s - 1]) or (e < F.shape[1] and F[y, e]):
                out.append(e - s)
    return out


def measure(img, loc):
    """Pixel measurements. img: RGB PIL. loc: output of locate()."""
    img = img.resize((640, int(640 * img.height / img.width)))
    w, h = img.size
    rgb = np.asarray(img)
    hsv = np.asarray(img.convert("HSV"))
    C = classes(hsv)
    D = C["black"]
    Dd = np.asarray(Image.fromarray((D * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9))) > 0   # dark within 4px
    lines = loc.get("lines") or []
    res = {"n_lines": len(lines), "typeface": loc.get("typeface"), "look": loc.get("look")}
    mask = np.zeros((h, w), bool)
    boxes, per_line, thick, line_colors = [], [], [], []
    for ln in lines:
        try:
            x0, y0, x1, y1 = box_px(ln["box"], w, h, pad=0.01)
        except Exception:
            continue
        if x1 - x0 < 4 or y1 - y0 < 4:
            continue
        boxes.append((x0, y0, x1, y1))
        sub = {k: v[y0:y1, x0:x1] for k, v in C.items()}
        near = Dd[y0:y1, x0:x1]
        cnt = {k: int((sub[k] & near).sum()) for k in CLS if k != "black"}
        tot_all = {k: int(sub[k].sum()) for k in CLS if k != "black"}
        use = cnt if sum(cnt.values()) >= 0.01 * (x1 - x0) * (y1 - y0) else tot_all
        dom = max(use, key=use.get) if sum(use.values()) else "none"
        line_colors.append(dom)
        fill = sub[dom] & (near if use is cnt else True) if dom != "none" else np.zeros_like(near)
        mask[y0:y1, x0:x1] |= fill
        if dom != "none" and fill.sum() > 20:
            F = np.zeros((h, w), bool); F[y0:y1, x0:x1] = fill
            t = runs_dark_next_to_fill(D[y0:y1, x0:x1], F[y0:y1, x0:x1])
            t = [v for v in t if v <= 0.12 * (y1 - y0)]       # longer dark runs are dark background / gaps, not outline
            if t:
                thick.append(float(np.median(t)) / (y1 - y0))      # outline thickness / line height
            med_fill = np.median(rgb[y0:y1, x0:x1][fill], axis=0)
            ex = (max(0, x0 - int(0.04 * w)), max(0, y0 - int(0.06 * h)), min(w, x1 + int(0.04 * w)), min(h, y1 + int(0.06 * h)))
            ring = np.ones((ex[3] - ex[1], ex[2] - ex[0]), bool)
            ring[y0 - ex[1]:y1 - ex[1], x0 - ex[0]:x1 - ex[0]] = False
            bg = np.median(rgb[ex[1]:ex[3], ex[0]:ex[2]][ring], axis=0)
            dk = rgb[y0:y1, x0:x1][D[y0:y1, x0:x1] & near[:, :]]
            per_line.append({"color": dom, "fill_vs_background_contrast": round(contrast(med_fill, bg), 2),
                             "fill_vs_outline_contrast": round(contrast(med_fill, np.median(dk, axis=0)), 2) if len(dk) > 10 else None,
                             "y_center": round((y0 + y1) / 2 / h, 3), "x_center": round((x0 + x1) / 2 / w, 3), "box": [x0 / w, y0 / h, x1 / w, y1 / h],
                             "height_ratio": round((y1 - y0) / h, 3), "width_ratio": round((x1 - x0) / w, 3), "chars": len((ln.get("text") or "").replace(" ", ""))})
    res["line_colors"] = line_colors
    res["per_line"] = per_line
    if boxes:
        ux0, uy0, ux1, uy1 = min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes)
        cx, cy = (ux0 + ux1) / 2 / w, (uy0 + uy1) / 2 / h
        res["text_bbox_share_pct"] = round(100 * sum((b[2] - b[0]) * (b[3] - b[1]) for b in boxes) / (w * h), 1)
        res["text_ink_share_pct"] = round(100 * mask.sum() / (w * h), 1)
        res["text_horizontal"] = "left" if cx < 0.4 else "right" if cx > 0.6 else "center"
        res["text_vertical"] = "top" if cy < 0.4 else "bottom" if cy > 0.6 else "middle"
        res["text_full_width_pct"] = round(100 * (ux1 - ux0) / w)
        res["chars_per_line"] = [p["chars"] for p in per_line]
        res["tallest_line_height_pct"] = round(100 * max(p["height_ratio"] for p in per_line), 1)
        res["outline_thickness_over_line_height"] = round(float(np.median(thick)), 3) if thick else None
        res["outline_detected"] = bool(thick) and float(np.median(thick)) > 0.02
        res["min_contrast_fill_vs_bg"] = min((p["fill_vs_background_contrast"] for p in per_line), default=None)
        res["_tb"] = (ux0 / w, uy0 / h, ux1 / w, uy1 / h)
        main = max(per_line, key=lambda p: p["height_ratio"]) if per_line else None
        if main:
            res["main_line_color"] = main["color"]
            res["main_line_vertical"] = "top" if main["y_center"] < 0.34 else "bottom" if main["y_center"] > 0.66 else "middle"
            res["main_line_horizontal"] = "left" if main["x_center"] < 0.4 else "right" if main["x_center"] > 0.6 else "center"
            res["main_line_height_pct"] = round(100 * main["height_ratio"], 1)
            res["main_line_width_pct"] = round(100 * main["width_ratio"])
            res["main_line_chars"] = main["chars"]
            res["two_tier"] = len(per_line) >= 2 and min(p["height_ratio"] for p in per_line) < 0.7 * main["height_ratio"]
        bgmask = np.ones((h, w), bool)
        for b in boxes:
            bgmask[b[1]:b[3], b[0]:b[2]] = False
        bg_v = hsv[..., 2][bgmask]
    else:
        bg_v = hsv[..., 2].ravel()
    res["background_mean_brightness_pct"] = round(100 * float(bg_v.mean()) / 255, 1)
    res["background_dark_pixels_pct"] = round(100 * float((bg_v < 70).mean()), 1)
    res["mean_saturation_pct"] = round(100 * float(hsv[..., 1].mean()) / 255, 1)
    fb = loc.get("face_box")
    if fb and len(fb) == 4:
        x0, y0, x1, y1 = box_px(fb, w, h)
        res["face_area_pct"] = round(100 * (x1 - x0) * (y1 - y0) / (w * h), 1)
        res["face_center_x_pct"] = round(100 * (x0 + x1) / 2 / w)
        res["face_height_pct"] = round(100 * (y1 - y0) / h)
        if boxes:
            ov = 0
            for b in boxes:
                ix = max(0, min(x1, b[2]) - max(x0, b[0])); iy = max(0, min(y1, b[3]) - max(y0, b[1]))
                ov = max(ov, 100 * ix * iy / max(1, (x1 - x0) * (y1 - y0)))
            res["text_face_overlap_pct_of_face"] = round(ov)
    else:
        res["face_area_pct"] = 0.0
    res.pop("_tb", None)
    return res


def contact_sheet(items, path, cols=6, cw=316, ch=178):
    """items: list of (PIL image, label)."""
    rows = (len(items) + cols - 1) // cols
    sh = Image.new("RGB", (cols * (cw + 8) + 8, rows * (ch + 8) + 8), (25, 25, 25))
    try:
        f = ImageFont.truetype(FONT, 22, index=0)
    except Exception:
        f = ImageFont.load_default()
    for i, (im, lab) in enumerate(items):
        x, y = 8 + (i % cols) * (cw + 8), 8 + (i // cols) * (ch + 8)
        sh.paste(im.resize((cw, ch), Image.LANCZOS), (x, y))
        d = ImageDraw.Draw(sh)
        d.rectangle((x, y, x + 150, y + 26), fill=(0, 0, 0)); d.text((x + 4, y + 1), lab, font=f, fill=(255, 255, 255))
    sh.save(path, "JPEG", quality=88)


def med(rows, f):
    xs = [f(r) for r in rows]
    xs = [x for x in xs if isinstance(x, (int, float))]
    return round(st.median(xs), 2) if xs else None


def share(rows, pred):
    return f"{sum(1 for r in rows if pred(r))}/{len(rows)}" if rows else "-"


def main(argv=None):
    argv = argv or sys.argv[1:]
    out = Path(argv[1]); out.mkdir(parents=True, exist_ok=True)
    res, imgs = [], {}
    for r in csv.DictReader(open(argv[0], encoding="utf-8")):
        im = fetch(r["video_id"])
        if im is None:
            res.append(dict(r, error="no image")); continue
        imgs[r["video_id"]] = im
        loc = locate(im)
        m = measure(im, loc) if "error" not in loc else {"error": loc["error"]}
        res.append(dict(r, **m)); print(r["group"], r["video_id"], m.get("line_colors"), m.get("text_ink_share_pct"), m.get("error", ""), flush=True)
    own = []
    for a in argv[2:]:
        label, path = a.split("=", 1)
        im = Image.open(path).convert("RGB"); loc = locate(im)
        m = measure(im, loc) if "error" not in loc else {"error": loc["error"]}
        own.append(dict(group="own", video_id=label, title=label, views=0, **m)); imgs[label] = im
    (out / "pixels.json").write_text(json.dumps(res + own, ensure_ascii=False, indent=1), encoding="utf-8")
    for g in ("hit", "base"):
        rows = sorted([r for r in res if r["group"] == g and r["video_id"] in imgs], key=lambda r: -int(r["views"]))
        contact_sheet([(imgs[r["video_id"]], f"{g[0].upper()}{i + 1:02d} {int(r['views']) // 1000}k") for i, r in enumerate(rows)], out / f"contact_{g}.jpg")
    ok = [r for r in res if "error" not in r]
    H = [r for r in ok if r["group"] == "hit"]; B = [r for r in ok if r["group"] == "base"]
    L = [f"| 指標(画素で測定。位置は Gemini の枠) | hit(n={len(H)}) | base(n={len(B)}) |", "|---|---|---|"]

    def row(name, f, kind="m"):
        if kind == "m":
            L.append(f"| {name}(中央値) | {med(H, f)} | {med(B, f)} |")
        else:
            L.append(f"| {name} | {share(H, f)} | {share(B, f)} |")
    row("文字あり", lambda r: r["n_lines"] > 0, "s")
    row("文字の行数", lambda r: r["n_lines"])
    row("文字インク面積/画面 %", lambda r: r.get("text_ink_share_pct"))
    row("文字枠面積/画面 %", lambda r: r.get("text_bbox_share_pct"))
    row("最大行の高さ/画面 %", lambda r: r.get("tallest_line_height_pct"))
    row("文字の横幅/画面 %", lambda r: r.get("text_full_width_pct"))
    row("縁取りあり(厚み>行高2%)", lambda r: r.get("outline_detected"), "s")
    row("縁取り厚み/行高", lambda r: r.get("outline_thickness_over_line_height"))
    row("文字色と背景の輝度比(最小)", lambda r: r.get("min_contrast_fill_vs_bg"))
    for col in ("white", "yellow", "red", "orange", "other_sat"):
        row(f"いずれかの行の主色が{col}", lambda r, c=col: c in (r.get("line_colors") or []), "s")
    row("2行以上で色が違う", lambda r: len(set(r.get("line_colors") or [])) >= 2, "s")
    for p in ("left", "right", "center"):
        row(f"文字が{p}寄り", lambda r, p=p: r.get("text_horizontal") == p, "s")
    for p in ("top", "middle", "bottom"):
        row(f"文字が{p}", lambda r, p=p: r.get("text_vertical") == p, "s")
    for p in ("top", "middle", "bottom"):
        row(f"最大行(主見出し)の位置={p}", lambda r, p=p: r.get("main_line_vertical") == p, "s")
    for p in ("left", "center", "right"):
        row(f"最大行の横位置={p}", lambda r, p=p: r.get("main_line_horizontal") == p, "s")
    row("最大行の高さ/画面 %", lambda r: r.get("main_line_height_pct"))
    row("最大行の横幅/画面 %", lambda r: r.get("main_line_width_pct"))
    row("最大行の文字数", lambda r: r.get("main_line_chars"))
    row("2段構成(小さい行+大きい行)", lambda r: r.get("two_tier"), "s")
    for col in ("white", "yellow", "red", "orange"):
        row(f"最大行の主色={col}", lambda r, c=col: r.get("main_line_color") == c, "s")
    row("背景の平均明るさ %", lambda r: r.get("background_mean_brightness_pct"))
    row("背景の暗い画素 %", lambda r: r.get("background_dark_pixels_pct"))
    row("平均彩度 %", lambda r: r.get("mean_saturation_pct"))
    row("顔の面積/画面 %", lambda r: r.get("face_area_pct"))
    row("顔あり", lambda r: (r.get("face_area_pct") or 0) > 0, "s")
    row("顔の中心x %", lambda r: r.get("face_center_x_pct"))
    row("文字と顔の重なり(顔に対する%)", lambda r: r.get("text_face_overlap_pct_of_face"))
    for tf in ("gothic_bold", "gothic_regular", "mincho", "brush_or_handwritten", "rounded", "impact_latin", "mixed", "none"):
        row(f"書体={tf}", lambda r, t=tf: r.get("typeface") == t, "s")
    top = sorted(H, key=lambda r: -int(r["views"]))[:10]
    L += ["", "## hit上位10本(1本ずつ)", "| # | 再生数 | 登録者 | 行数 | 主色(行ごと) | 縁取り厚み/行高 | 文字面積% | 最大行(色・位置・高さ%・幅%) | 顔面積% | 書体 | Gemini記述 | video_id |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(top, 1):
        L.append(f"| H{i:02d} | {int(r['views']):,} | {r['subs']} | {r['n_lines']} | {'/'.join(r.get('line_colors') or [])} | {r.get('outline_thickness_over_line_height')} | {r.get('text_ink_share_pct')} | {r.get('main_line_color')}・{r.get('main_line_vertical')}・{r.get('main_line_height_pct')}・{r.get('main_line_width_pct')} | {r.get('face_area_pct')} | {r.get('typeface')} | {r.get('look')} | {r['video_id']} |")
    ties = [r for r in B if r.get("line_colors") and r.get("outline_detected")]
    L += ["", "## 反例: base群で『縁取りあり+黄/白/赤の大文字』(同じ型で伸びなかった)", "| 再生数 | 主色 | 縁取り | 文字面積% | 顔面積% | Gemini記述 | video_id |", "|---|---|---|---|---|---|---|"]
    for r in sorted(ties, key=lambda r: -int(r["views"]))[:8]:
        L.append(f"| {int(r['views']):,} | {'/'.join(r['line_colors'])} | {r.get('outline_thickness_over_line_height')} | {r.get('text_ink_share_pct')} | {r.get('face_area_pct')} | {r.get('look')} | {r['video_id']} |")
    L += ["", "## 自作サムネ(同じ測定)", "| ラベル | 行数 | 主色 | 縁取り厚み/行高 | 文字面積% | 位置 | 輝度比 | 顔面積% | 重なり% |", "|---|---|---|---|---|---|---|---|---|"]
    for r in own:
        L.append(f"| {r['video_id']} | {r.get('n_lines')} | {'/'.join(r.get('line_colors') or [])} | {r.get('outline_thickness_over_line_height')} | {r.get('text_ink_share_pct')} | {r.get('main_line_color')}・{r.get('main_line_vertical')}・{r.get('main_line_height_pct')}・{r.get('main_line_width_pct')} | {r.get('min_contrast_fill_vs_bg')} | {r.get('face_area_pct')} | {r.get('text_face_overlap_pct_of_face')} |")
    (out / "pixels_summary.md").write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L)); print("errors:", len(res) - len(ok))
    return 0


if __name__ == "__main__":
    sys.exit(main())
