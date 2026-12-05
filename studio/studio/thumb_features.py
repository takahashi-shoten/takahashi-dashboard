"""Measure thumbnail features of a sample (experiments/thumbs/sample.csv) with Gemini vision, compare hit vs base groups.
Public thumbnails are fetched only to measure composition (not stored in the repo, not reused). Usage: python -m studio.thumb_features SAMPLE_CSV OUT_DIR [LOCAL_LABEL=PATH ...]"""
import base64
import csv
import io
import json
import statistics as st
import sys
import time
from pathlib import Path

import requests
from PIL import Image

from . import gemini

MODEL = "gemini-3.8-flash"
PROMPT = """You analyse a YouTube thumbnail for a measurement study. Look only at the image. Return ONLY a JSON object with these keys:
text_present (bool), text_chars (integer: number of visible characters in the largest text block, count kana/kanji/latin each as 1, spaces not), text_total_chars (integer, all visible text),
text_lines (integer), text_height_ratio (number 0-1: height of the tallest text line divided by image height), text_color (one of white,yellow,red,black,multi,none),
text_has_outline_or_box (bool), text_kind (one of question,claim,label_or_name,number_stat,none),
face_present (bool), face_count (integer), face_size (one of none,small,medium,large; large = a face covers more than 20% of the image), face_emotion (one of none,neutral,fear,shock,anger,sorrow,determination,joy),
gaze_to_camera (bool), main_subject (one of person_closeup,crowd_or_army,battlefield,building,map_or_chart,document_or_object,painting_portrait,landscape,other),
focal_points (integer 1,2 or 3 meaning 3 or more), background (one of dark,mid,bright), palette (one of warm,cool,monochrome,high_contrast),
medium (one of photo,painting_or_illustration,cg_or_ai_render,mixed), readable_at_168px_width (integer 1-5: 5 = the key text/subject is clearly readable when the image is shrunk to 168 pixels wide),
text_repeats_title (bool: the image text mostly repeats the words of the given title), has_number_or_symbol (bool: number, arrow, circle, exclamation or question mark graphics).
"""


def fetch(vid):
    for name in ("maxresdefault", "hqdefault"):
        r = requests.get(f"https://i.ytimg.com/vi/{vid}/{name}.jpg", timeout=30)
        if r.status_code == 200 and len(r.content) > 5000:
            return Image.open(io.BytesIO(r.content)).convert("RGB")
    return None


def classify(img, title):
    buf = io.BytesIO(); img.resize((640, int(640 * img.height / img.width))).save(buf, "JPEG", quality=85)
    body = {"contents": [{"role": "user", "parts": [{"text": PROMPT + f"\nTitle: {title}"},
                                                    {"inlineData": {"mimeType": "image/jpeg", "data": base64.b64encode(buf.getvalue()).decode()}}]}],
            "generationConfig": {"responseMimeType": "application/json", "temperature": 0}}
    for k in range(3):
        try:
            resp = gemini.generate_content(MODEL, body, timeout=120)
            return json.loads(gemini.text_of(resp))
        except Exception as e:
            err = str(e)[:150]; time.sleep(4)
    return {"error": err}


def share(rows, key, val=True):
    xs = [r[key] for r in rows if key in r]
    return round(sum(1 for x in xs if x == val) / len(xs), 2) if xs else None


def med(rows, key):
    xs = [r[key] for r in rows if isinstance(r.get(key), (int, float))]
    return round(st.median(xs), 2) if xs else None


def main(argv=None):
    argv = argv or sys.argv[1:]
    out = Path(argv[1]); out.mkdir(parents=True, exist_ok=True)
    res = []
    for r in csv.DictReader(open(argv[0], encoding="utf-8")):
        img = fetch(r["video_id"])
        f = classify(img, r["title"]) if img else {"error": "no image"}
        res.append(dict(r, **f)); print(r["group"], r["video_id"], f.get("text_chars"), f.get("face_size"), f.get("error", ""), flush=True)
    for a in argv[2:]:
        label, path = a.split("=", 1)
        f = classify(Image.open(path).convert("RGB"), label)
        res.append({"group": "own", "video_id": label, "title": label, "views": 0, **f})
    (out / "features.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    ok = [r for r in res if "error" not in r]
    lines = ["| 指標 | hit(n=%d) | base(n=%d) |" % (len([r for r in ok if r['group'] == 'hit']), len([r for r in ok if r['group'] == 'base'])), "|---|---|---|"]
    H = [r for r in ok if r["group"] == "hit"]; B = [r for r in ok if r["group"] == "base"]
    for name, key, kind in [("文字あり", "text_present", "s"), ("最大文字ブロックの文字数(中央値)", "text_chars", "m"), ("文字の高さ/画像高(中央値)", "text_height_ratio", "m"),
                            ("文字行数(中央値)", "text_lines", "m"), ("文字が題名の繰り返し", "text_repeats_title", "s"), ("縁取り/囲みあり", "text_has_outline_or_box", "s"),
                            ("顔あり", "face_present", "s"), ("顔 large", "face_size", "L"), ("カメラ目線", "gaze_to_camera", "s"), ("焦点1つ", "focal_points", "1"),
                            ("背景 dark", "background", "D"), ("背景 bright", "background", "Bt"), ("数字/記号あり", "has_number_or_symbol", "s"), ("168px可読性(中央値 1-5)", "readable_at_168px_width", "m")]:
        def v(rows):
            if kind == "s": return share(rows, key)
            if kind == "m": return med(rows, key)
            tgt = {"L": "large", "1": 1, "D": "dark", "Bt": "bright"}[kind]
            return share(rows, key, tgt)
        lines.append(f"| {name} | {v(H)} | {v(B)} |")
    for k in ("main_subject", "text_color", "face_emotion", "medium", "palette"):
        for grp, rows in (("hit", H), ("base", B)):
            c = {}
            for r in rows: c[r.get(k)] = c.get(r.get(k), 0) + 1
            lines.append(f"| {k} / {grp} | {dict(sorted(c.items(), key=lambda x: -x[1]))} | |")
    own = [r for r in ok if r["group"] == "own"]
    for r in own:
        lines.append(f"| own {r['video_id']} | chars={r.get('text_chars')} h={r.get('text_height_ratio')} face={r.get('face_size')} focal={r.get('focal_points')} bg={r.get('background')} read168={r.get('readable_at_168px_width')} | |")
    (out / "summary.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    print("errors:", len(res) - len(ok))
    return 0


if __name__ == "__main__":
    sys.exit(main())
