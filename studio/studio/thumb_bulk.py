"""Large-scale thumbnail study: Japanese history/sengoku videos from the research DB (ytr.sqlite), pixel-level features for ALL (free),
Gemini (cheap) only for the top/bottom slices. hit = top quartile of views inside the same channel-size band, base = bottom quartile.
Images are fetched (public thumbnails, polite rate) only to measure; they are not committed. Contact sheets go to a side branch only.
Usage: python -m studio.thumb_bulk YTR_SQLITE OUT_DIR [MAX_VIDEOS]"""
import csv
import io
import json
import math
import re
import statistics as st
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import requests
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from . import gemini, thumb_pixels as tp

KW = "戦国|信長|秀吉|家康|武将|武田|上杉|本能寺|関ヶ原|日本史|歴史|幕末|明治|江戸|鎌倉|平安|源平|大名|侍|武士|偉人|真田|伊達|徳川|豊臣|織田|光秀|三成|坂本龍馬|新選組|城"
W, H = 320, 180
FONT = tp.FONT
_cv = None


def haar():
    global _cv
    if _cv is None:
        import cv2
        _cv = (cv2, cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_alt2.xml"))
    return _cv


def select(db, limit=None):
    import sqlite3
    c = sqlite3.connect(db)
    c.execute("create temp table lv as select video_id, view_count, max(observed_at) o from video_snapshots group by video_id")
    c.execute("create temp table ls as select channel_id, subscriber_count, max(observed_at) o from channel_snapshots where subscribers_hidden=0 group by channel_id")
    rows = c.execute("select v.video_id,v.title,v.duration_s,v.published_at,lv.view_count,ls.subscriber_count,v.channel_id from videos v join lv using(video_id) "
                     "join ls on ls.channel_id=v.channel_id where v.unavailable_at is null and v.duration_s>=300 and ls.subscriber_count>=100").fetchall()
    rx = re.compile(KW)
    sel = [dict(video_id=r[0], title=r[1], duration_s=r[2], published=r[3], views=int(r[4] or 0), subs=int(r[5]), channel=r[6]) for r in rows
           if re.search(r"[ぁ-んァ-ン]", r[1] or "") and rx.search(r[1] or "")]
    sel.sort(key=lambda r: r["subs"])
    n = len(sel); k = 5                                  # 5 channel-size bands of equal video count
    for i, r in enumerate(sel):
        r["band"] = min(k - 1, i * k // n)
    for b in range(k):
        grp = sorted([r for r in sel if r["band"] == b], key=lambda r: (r["views"], r["views"] / max(1, r["subs"])))
        for i, r in enumerate(grp):
            r["pct"] = i / max(1, len(grp) - 1)
    for r in sel:
        r["group"] = "hit" if r["pct"] >= 0.75 else "base" if r["pct"] <= 0.25 else "mid"
        r["rel"] = r["views"] / max(1, r["subs"])
    if limit:
        sel = sorted(sel, key=lambda r: r["video_id"])[:limit]
    return sel


def fetch(vid, sess):
    for name in ("maxresdefault", "hqdefault"):
        for _ in range(2):
            try:
                r = sess.get(f"https://i.ytimg.com/vi/{vid}/{name}.jpg", timeout=30)
            except Exception:
                time.sleep(1); continue
            if r.status_code == 200 and len(r.content) > 5000:
                im = Image.open(io.BytesIO(r.content)).convert("RGB")
                if name == "hqdefault" and im.size == (480, 360):
                    im = im.crop((0, 45, 480, 315))      # remove letterbox bars
                return im
            break
    return None


def auto_features(im):
    """Free pixel measurement. Text is found as outlined fill-colour pixels (white/yellow/red/orange next to near-black)."""
    from scipy import ndimage as ndi
    im = im.resize((W, H), Image.LANCZOS)
    rgb = np.asarray(im); hsv = np.asarray(im.convert("HSV"))
    C = tp.classes(hsv)
    D = C["black"]
    Dn = np.asarray(Image.fromarray((D * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))) > 0
    fill = C["white"] | C["yellow"] | C["red"] | C["orange"]
    T = fill & Dn
    T = ndi.binary_closing(T, np.ones((3, 3), bool))
    lab, nlab = ndi.label(T)
    if nlab:
        sz = ndi.sum(T, lab, range(1, nlab + 1))
        keep = np.isin(lab, [i + 1 for i, s in enumerate(sz) if s >= 12])
        T = T & keep
    rows = T.sum(1) >= max(4, int(0.06 * W))
    bands, y = [], 0
    while y < H:
        if rows[y]:
            y0 = y
            while y < H and (rows[y] or (y + 1 < H and rows[y + 1]) or (y + 2 < H and rows[y + 2])):
                y += 1
            if y - y0 >= 8:
                bands.append((y0, y))
        y += 1
    lines = []
    for y0, y1 in bands[:6]:
        sub = T[y0:y1]
        cols = np.where(sub.sum(0) > 0)[0]
        if len(cols) < 12:
            continue
        x0, x1 = int(np.percentile(cols, 2)), int(np.percentile(cols, 98))
        cnt = {k: int((C[k][y0:y1] & sub).sum()) for k in ("white", "yellow", "red", "orange")}
        col = max(cnt, key=cnt.get)
        m = C[col][y0:y1] & sub
        med = np.median(rgb[y0:y1][m], axis=0) if m.sum() > 5 else np.array([255, 255, 255])
        ry0, ry1 = max(0, y0 - 10), min(H, y1 + 10)
        ring = np.ones((ry1 - ry0, W), bool); ring[y0 - ry0:y1 - ry0, :] = False
        ringpx = rgb[ry0:ry1][ring]
        bg = np.median(ringpx, axis=0) if len(ringpx) else np.array([0, 0, 0])
        lines.append(dict(color=col, y_center=(y0 + y1) / 2 / H, x_center=(x0 + x1) / 2 / W, h=(y1 - y0) / H, w=(x1 - x0) / W, contrast=tp.contrast(med, bg), ink=int(sub.sum())))
    occ = ndi.binary_dilation(T, np.ones((7, 7), bool))                           # fill + ~3px outline at 320px scale
    res = {"text_found": bool(lines), "n_lines": len(lines), "text_ink_pct": round(100 * float(T.sum()) / (W * H), 2),
           "text_occ_pct": round(100 * float(occ.sum()) / (W * H), 2),
           "text_bbox_pct": round(100 * sum(l["h"] * l["w"] for l in lines), 2)}
    if lines:
        mn = max(lines, key=lambda l: l["h"])
        res.update(main_color=mn["color"], main_vertical="top" if mn["y_center"] < 0.34 else "bottom" if mn["y_center"] > 0.66 else "middle",
                   main_horizontal="left" if mn["x_center"] < 0.4 else "right" if mn["x_center"] > 0.6 else "center",
                   main_h_pct=round(100 * mn["h"], 1), main_w_pct=round(100 * mn["w"], 1), main_contrast=round(mn["contrast"], 2),
                   two_tier=len(lines) >= 2 and min(l["h"] for l in lines) < 0.7 * mn["h"],
                   any_white=any(l["color"] == "white" for l in lines), any_yellow=any(l["color"] == "yellow" for l in lines), any_red=any(l["color"] == "red" for l in lines),
                   line_colors="/".join(l["color"] for l in lines), n_colors=len({l["color"] for l in lines}), outline_text=True)
    bgm = np.ones((H, W), bool)
    for y0, y1 in bands[:6]:
        bgm[y0:y1, :] = False
    v = hsv[..., 2][bgm] if bgm.any() else hsv[..., 2].ravel()
    Hh, S, V = hsv[..., 0].astype(int), hsv[..., 1].astype(int), hsv[..., 2].astype(int)
    warm = ((Hh < 40) | (Hh > 235)) & (S > 70) & (V > 50)
    res.update(bg_brightness_pct=round(100 * float(v.mean()) / 255, 1), bg_dark_pct=round(100 * float((v < 70).mean()), 1), saturation_pct=round(100 * float(hsv[..., 1].mean()) / 255, 1),
               warm_pct=round(100 * float(warm.mean()), 1), red_pct=round(100 * float(C["red"].mean()), 1), yellow_pct=round(100 * float(C["yellow"].mean()), 1))
    cv2, casc = haar()
    gray = cv2.equalizeHist(cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY))
    fs = casc.detectMultiScale(gray, 1.1, 4, minSize=(16, 16))
    if len(fs):
        x, y, w, h = max(fs, key=lambda f: f[2] * f[3])
        res.update(haar_face=True, haar_face_area_pct=round(100 * w * h / (W * H), 1), haar_face_x_pct=round(100 * (x + w / 2) / W), haar_face_n=int(len(fs)))
    else:
        res.update(haar_face=False, haar_face_area_pct=0.0, haar_face_n=0)
    return res


def wilson(k, n, z=1.96):
    if n == 0:
        return (0, 0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    m = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - m, c + m)


def boot_median_ci(xs, n=1000):
    xs = np.asarray(xs, float)
    if len(xs) < 5:
        return (None, None)
    rng = np.random.default_rng(0)
    ms = [np.median(rng.choice(xs, len(xs))) for _ in range(n)]
    return (float(np.percentile(ms, 2.5)), float(np.percentile(ms, 97.5)))


def contact(items, path, cols=8, cw=240, ch=135):
    rows = (len(items) + cols - 1) // cols
    sh = Image.new("RGB", (cols * (cw + 6) + 6, rows * (ch + 6) + 6), (25, 25, 25))
    f = ImageFont.truetype(FONT, 18, index=0)
    d = ImageDraw.Draw(sh)
    for i, (im, lab) in enumerate(items):
        x, y = 6 + (i % cols) * (cw + 6), 6 + (i // cols) * (ch + 6)
        sh.paste(im.resize((cw, ch), Image.LANCZOS), (x, y))
        d.rectangle((x, y, x + 120, y + 20), fill=(0, 0, 0)); d.text((x + 3, y), lab, font=f, fill=(255, 255, 255))
    sh.save(path, "JPEG", quality=85)


def main(argv=None):
    argv = argv or sys.argv[1:]
    db, out = argv[0], Path(argv[1]); out.mkdir(parents=True, exist_ok=True)
    limit = int(argv[2]) if len(argv) > 2 else None
    vids = select(db, limit)
    print("selected", len(vids), {g: sum(1 for v in vids if v["group"] == g) for g in ("hit", "mid", "base")}, flush=True)
    sess = requests.Session(); sess.headers["User-Agent"] = "thumb-study/0.1"
    lock = threading.Lock(); keep = {}; done = [0]

    def work(v):
        time.sleep(0.12)
        im = fetch(v["video_id"], sess)
        if im is None:
            v["error"] = "no image"; return
        try:
            v.update(auto_features(im))
        except Exception as e:
            v["error"] = "feat:" + str(e)[:80]; return
        with lock:
            keep[v["video_id"]] = im.resize((480, 270), Image.LANCZOS) if v["group"] != "mid" and (v["pct"] >= 0.88 or v["pct"] <= 0.12) else None
            done[0] += 1
            if done[0] % 200 == 0:
                print("done", done[0], flush=True)
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(work, vids))
    ok = [v for v in vids if "error" not in v]
    print("ok", len(ok), "errors", len(vids) - len(ok), flush=True)
    with open(out / "features.csv", "w", newline="", encoding="utf-8") as f:
        keys = sorted({k for v in ok for k in v})
        w = csv.DictWriter(f, keys); w.writeheader(); w.writerows(ok)
    H_ = [v for v in ok if v["group"] == "hit"]; B_ = [v for v in ok if v["group"] == "base"]
    L = [f"# 戦国・歴史(日本語・8分以上)サムネ大規模測定", "",
         f"- 母集団: 研究DB(ytr)の日本語・題名にキーワードを含む長尺 {len(vids)} 本(取得成功 {len(ok)})。登録者数帯(5分位)ごとに再生数の上位25%=hit({len(H_)})、下位25%=base({len(B_)})。",
         "- 限界: 母集団は検索で拾えた動画に限る(全体の標本ではない)。再生数は観測時点。相関のみで因果ではない。自動の文字検出は『縁取りされた白/黄/赤/橙の塊』のため、縁取りのない文字・赤以外の色の文字は拾えない。顔は Haar 検出(絵・イラストは検出しにくい)。", ""]
    feats_bin = [("text_found", "文字(縁取り)検出あり"), ("two_tier", "2段構成"), ("any_white", "白文字あり"), ("any_yellow", "黄文字あり"), ("any_red", "赤文字あり"),
                 ("haar_face", "顔検出あり(Haar)")]
    feats_cat = [("main_vertical", ["top", "middle", "bottom"]), ("main_horizontal", ["left", "center", "right"]), ("main_color", ["white", "yellow", "red", "orange"])]
    feats_num = [("n_lines", "文字行数"), ("text_ink_pct", "文字インク面積%"), ("text_occ_pct", "文字+縁取りの占有面積%"), ("text_bbox_pct", "文字行の枠の面積%(行ごとの外接矩形の合計)"), ("main_h_pct", "最大行の高さ%"), ("main_w_pct", "最大行の横幅%"), ("main_contrast", "最大行の輝度比"),
                 ("n_colors", "文字色の数"), ("bg_brightness_pct", "背景の明るさ%"), ("bg_dark_pct", "背景の暗い画素%"), ("saturation_pct", "彩度%"), ("warm_pct", "暖色%"),
                 ("red_pct", "赤の画素%"), ("yellow_pct", "黄の画素%"), ("haar_face_area_pct", "顔(Haar)面積%")]
    L += ["## 二値特徴(hit率・リフト)", "| 特徴 | hit | base | hit割合[95%CI] | base割合[95%CI] | 比(hit/base) |", "|---|---|---|---|---|---|"]

    def rate_rows(name, pred):
        kh = sum(1 for v in H_ if pred(v)); kb = sum(1 for v in B_ if pred(v))
        a, b = wilson(kh, len(H_)), wilson(kb, len(B_))
        r = (kh / len(H_)) / (kb / len(B_)) if kb and H_ and B_ else float("nan")
        L.append(f"| {name} | {kh}/{len(H_)} | {kb}/{len(B_)} | {kh / max(1, len(H_)):.2f} [{a[0]:.2f},{a[1]:.2f}] | {kb / max(1, len(B_)):.2f} [{b[0]:.2f},{b[1]:.2f}] | {r:.2f} |")
    for k, n in feats_bin:
        rate_rows(n, lambda v, k=k: bool(v.get(k)))
    for k, vals in feats_cat:
        for val in vals:
            rate_rows(f"{k}={val}", lambda v, k=k, val=val: v.get(k) == val)
    from scipy.stats import mannwhitneyu
    L += ["", "## 連続特徴(中央値[bootstrap 95%CI]、Mann-Whitney p)", "| 特徴 | hit | base | p |", "|---|---|---|---|"]
    for k, n in feats_num:
        xh = [v[k] for v in H_ if isinstance(v.get(k), (int, float))]; xb = [v[k] for v in B_ if isinstance(v.get(k), (int, float))]
        if len(xh) < 5 or len(xb) < 5:
            continue
        ch, cb = boot_median_ci(xh), boot_median_ci(xb)
        p = mannwhitneyu(xh, xb).pvalue
        L.append(f"| {n} | {np.median(xh):.2f} [{ch[0]:.2f},{ch[1]:.2f}] (n={len(xh)}) | {np.median(xb):.2f} [{cb[0]:.2f},{cb[1]:.2f}] (n={len(xb)}) | {p:.3g} |")
    dist = {}
    L += ["", "## 分布(p25 / 中央値 / p75 / p90)。サムネの提出前チェックはこの hit 分布で行う", "| 特徴 | hit上位四分位(pct>=0.9)の p25/p50/p75/p90 | hit全体 | base全体 |", "|---|---|---|---|"]
    topq = [v for v in H_ if v["pct"] >= 0.9]
    for k, n in [("text_ink_pct", "文字インク%"), ("text_occ_pct", "文字+縁取り占有%"), ("text_bbox_pct", "文字枠面積%"), ("main_h_pct", "最大行の高さ%"), ("main_w_pct", "最大行の横幅%"), ("n_lines", "行数")]:
        def q(rows):
            xs = [v[k] for v in rows if isinstance(v.get(k), (int, float))]
            return [float(np.percentile(xs, x)) for x in (25, 50, 75, 90)] if xs else None
        dist[k] = {"top_hit": q(topq), "hit": q(H_), "base": q(B_)}
        f = lambda a: "/".join(f"{x:.1f}" for x in a) if a else "-"
        L.append(f"| {n} | {f(dist[k]['top_hit'])} (n={len(topq)}) | {f(dist[k]['hit'])} | {f(dist[k]['base'])} |")
    (out / "hit_distribution.json").write_text(json.dumps(dist, indent=1), encoding="utf-8")
    # multivariate: logistic regression hit vs base, standardised features, channel band as control
    try:
        import statsmodels.api as sm
        cols = ["text_ink_pct", "main_h_pct", "main_w_pct", "bg_dark_pct", "saturation_pct", "warm_pct", "haar_face_area_pct", "n_lines", "main_contrast"]
        rows = [v for v in H_ + B_ if all(isinstance(v.get(c), (int, float)) for c in cols)]
        X = np.array([[v[c] for c in cols] + [1.0 if v.get("main_vertical") == "bottom" else 0.0, 1.0 if v.get("two_tier") else 0.0, 1.0 if v.get("any_red") else 0.0] + [1.0 if v["band"] == b else 0.0 for b in range(1, 5)] for v in rows])
        names = cols + ["main_bottom", "two_tier", "any_red"] + [f"band{b}" for b in range(1, 5)]
        mu, sd = X[:, :len(cols)].mean(0), X[:, :len(cols)].std(0) + 1e-9
        X[:, :len(cols)] = (X[:, :len(cols)] - mu) / sd
        y = np.array([1 if v["group"] == "hit" else 0 for v in rows])
        res = sm.Logit(y, sm.add_constant(X)).fit(disp=0)
        L += ["", f"## 多変量ロジスティック回帰(hit=1/base=0, n={len(rows)}, 連続変数は標準化。帯域をダミーで制御)", "| 変数 | オッズ比(1SDまたは有無) | 95%CI | p |", "|---|---|---|---|"]
        ci = res.conf_int()
        for i, nme in enumerate(["const"] + names):
            if nme == "const" or nme.startswith("band"):
                continue
            L.append(f"| {nme} | {math.exp(res.params[i]):.2f} | [{math.exp(ci[i][0]):.2f},{math.exp(ci[i][1]):.2f}] | {res.pvalues[i]:.3g} |")
        L.append(f"\n疑似R2={res.prsquared:.3f}(小さい=特徴だけでは hit/base をほとんど説明できない)")
    except Exception as e:
        L.append(f"\n(多変量回帰は実行できず: {e})")
    # contact sheets (top 200 hit; top 100 / bottom 100 base for comparison)
    topn = sorted([v for v in H_ if keep.get(v["video_id"]) is not None], key=lambda v: -v["pct"] * 1e9 - v["views"])
    topn = sorted(H_, key=lambda v: (-v["pct"], -v["rel"]))
    top200 = [v for v in topn if keep.get(v["video_id"]) is not None][:200]
    for i in range(0, len(top200), 100):
        contact([(keep[v["video_id"]], f"H{i + j + 1:03d} {v['views'] // 1000}k") for j, v in enumerate(top200[i:i + 100])], out / f"contact_hit_{i // 100 + 1}.jpg")
    bot = sorted([v for v in B_ if keep.get(v["video_id"]) is not None], key=lambda v: (v["pct"], v["rel"]))[:100]
    contact([(keep[v["video_id"]], f"B{j + 1:03d} {v['views'] // 1000}k") for j, v in enumerate(bot)], out / "contact_base_1.jpg")
    L.append(f"\nコンタクトシート: hit上位{len(top200)}本(contact_hit_*.jpg)、base下位{len(bot)}本(contact_base_1.jpg)。")
    # Gemini slice: face boxes etc. for top/bottom 300 (cost recorded)
    gem = []
    cost = {"input_tokens": 0, "output_tokens": 0, "calls": 0, "errors": 0}
    topg = sorted(H_, key=lambda v: (-v["pct"], -v["rel"]))[:300]; botg = sorted(B_, key=lambda v: (v["pct"], v["rel"]))[:300]
    slice_ = [v for v in topg + botg if keep.get(v["video_id"]) is not None]
    print("gemini slice", len(slice_), flush=True)

    def g(v):
        im = keep[v["video_id"]]
        buf = io.BytesIO(); im.save(buf, "JPEG", quality=85)
        loc = tp.locate(Image.open(io.BytesIO(buf.getvalue())))
        with lock:
            cost["calls"] += 1
            if "error" in loc:
                cost["errors"] += 1
        if "error" in loc:
            return
        m = tp.measure(im, loc)
        gem.append(dict(video_id=v["video_id"], group=v["group"], views=v["views"], subs=v["subs"], title=v["title"], pct=v["pct"], **{k: m.get(k) for k in (
            "n_lines", "typeface", "look", "face_area_pct", "face_center_x_pct", "face_height_pct", "text_face_overlap_pct_of_face", "main_line_vertical", "main_line_horizontal",
            "main_line_height_pct", "main_line_width_pct", "main_line_color", "text_ink_share_pct", "outline_thickness_over_line_height", "min_contrast_fill_vs_bg", "two_tier")}))
    if slice_ and gemini.api_key():
        with ThreadPoolExecutor(3) as ex:
            list(ex.map(g, slice_))
    (out / "gemini_slice.json").write_text(json.dumps(gem, ensure_ascii=False, indent=1), encoding="utf-8")
    GH = [r for r in gem if r["group"] == "hit"]; GB = [r for r in gem if r["group"] == "base"]
    L += ["", f"## Gemini(位置の枠)併用: 上位{len(GH)} / 下位{len(GB)}本(70%以上の再現可能な測定のみ)", "| 指標 | hit上位 | base下位 |", "|---|---|---|"]

    def gr(name, f, kind):
        if kind == "s":
            L.append(f"| {name} | {sum(1 for r in GH if f(r))}/{len(GH)} | {sum(1 for r in GB if f(r))}/{len(GB)} |")
        else:
            xh = [f(r) for r in GH if isinstance(f(r), (int, float))]; xb = [f(r) for r in GB if isinstance(f(r), (int, float))]
            L.append(f"| {name}(中央値) | {np.median(xh) if xh else None} | {np.median(xb) if xb else None} |")
    gr("顔あり(Gemini枠)", lambda r: (r.get("face_area_pct") or 0) > 0, "s")
    gr("顔の面積%", lambda r: r.get("face_area_pct"), "m")
    gr("顔の中心x%", lambda r: r.get("face_center_x_pct") if (r.get("face_area_pct") or 0) > 0 else None, "m")
    gr("顔の高さ%", lambda r: r.get("face_height_pct") if (r.get("face_area_pct") or 0) > 0 else None, "m")
    gr("文字と顔の重なり>10%", lambda r: (r.get("text_face_overlap_pct_of_face") or 0) > 10, "s")
    gr("文字インク%(Gemini枠内の画素)", lambda r: r.get("text_ink_share_pct"), "m")
    gr("最大行の高さ%", lambda r: r.get("main_line_height_pct"), "m")
    gr("最大行の横幅%", lambda r: r.get("main_line_width_pct"), "m")
    gr("最大行=下段", lambda r: r.get("main_line_vertical") == "bottom", "s")
    gr("2段構成", lambda r: r.get("two_tier"), "s")
    gr("書体=明朝系", lambda r: r.get("typeface") == "mincho", "s")
    gr("書体=太ゴシック", lambda r: r.get("typeface") == "gothic_bold", "s")
    for col in ("white", "yellow", "red", "orange"):
        gr(f"最大行の主色={col}", lambda r, c=col: r.get("main_line_color") == c, "s")
    # agreement of free detector vs Gemini boxes (validation of the free detector)
    byid = {v["video_id"]: v for v in ok}
    agree = [(byid[r["video_id"]].get("main_vertical"), r.get("main_line_vertical")) for r in gem if r["video_id"] in byid and r.get("main_line_vertical") and byid[r["video_id"]].get("main_vertical")]
    if agree:
        L += ["", f"## 無料の自動文字検出の検証(Gemini枠との比較, n={len(agree)}): 主見出しの上下位置の一致率 {sum(1 for a, b in agree if a == b) / len(agree):.2f}。"
              f"自動検出で文字を見つけられた割合(Gemini枠が文字ありの画像中) {sum(1 for r in gem if r.get('n_lines') and byid.get(r['video_id'], {}).get('text_found')) / max(1, sum(1 for r in gem if r.get('n_lines'))):.2f}"]
    cost.update(tp.USAGE)
    cost["note"] = "Gemini flash の単価は台帳に未登録のため金額は未換算(トークン数・呼び出し回数・失敗数は実測)。"
    (out / "gemini_cost.json").write_text(json.dumps(cost, ensure_ascii=False, indent=1), encoding="utf-8")
    L += ["", f"Gemini呼び出し: {cost['calls']} 回、失敗 {cost['errors']}、入力 {cost['input_tokens']:,} / 出力 {cost['output_tokens']:,} / 思考 {cost['thought_tokens']:,} トークン。{cost['note']}"]
    (out / "stats.md").write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
