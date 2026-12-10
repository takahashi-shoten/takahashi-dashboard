"""Rebuild the beauty_sns cost ledger from GitHub Actions run logs (one-off, 2026-12-07; PROTOCOL 9c).
Needs `gh` and the run logs: for each run id -> `gh api repos/<repo>/actions/runs/<id>/logs` (zip). Parses the usage lines the modules print.
Prices (all labelled in price_basis; none verified against the bill):
  gemini-3.1-flash-image  output tokens: USD 60 / 1M  (studio/produce.py IMAGE_USD_PER_M_TOKENS, 'Google list price'); input tokens not priced (<200 tokens/image)
  gemini-3.8-flash        input USD 0.75 / 1M, output(+thoughts) USD 3.8 / 1M: back-solved from two logged reel_moments cost lines (video_analysis price table)
  gemini-omni-1.1-flash   video: UNVERIFIED. base = USD 0.07/s x 5 s (kitsuke_motion.py comment); high sensitivity = output tokens priced like image tokens (USD 60/1M)
Usage: python -m studio.cost_backfill <dir_with_zips> <out_csv>"""
import csv
import glob
import re
import sys
import zipfile
from pathlib import Path

from .costledger import COLUMNS, USD_JPY

RUNS = {  # run_id -> (date, module, model)
    "45810199498": ("2026-11-26T11:23", "kitsuke_scene", "gemini-3.1-flash-image"), "45812746214": ("2026-11-26T11:40", "kitsuke_scene", "gemini-3.1-flash-image"),
    "45817932850": ("2026-11-26T12:15", "kitsuke_scene", "gemini-3.1-flash-image"), "45825403128": ("2026-11-26T13:03", "kitsuke_scene", "gemini-3.1-flash-image"),
    "45810899930": ("2026-11-26T11:28", "kitsuke_motion", "gemini-omni-1.1-flash"), "45811415880": ("2026-11-26T11:31", "kitsuke_motion", "gemini-omni-1.1-flash"),
    "45811737445": ("2026-11-26T11:33", "kitsuke_motion", "gemini-omni-1.1-flash"), "45812930842": ("2026-11-26T11:42", "kitsuke_motion", "gemini-omni-1.1-flash"),
    "45830062506": ("2026-11-26T13:32", "kitsuke_motion", "gemini-omni-1.1-flash"), "45830877373": ("2026-11-26T13:37", "kitsuke_motion", "gemini-omni-1.1-flash"),
    "45818963185": ("2026-11-26T12:21", "kimono_refs", "gemini-3.8-flash"), "45819486624": ("2026-11-26T12:25", "kimono_refs", "gemini-3.8-flash"),
    "45820427431": ("2026-11-26T12:31", "kimono_refs", "gemini-3.8-flash"),
    "45921231625": ("2026-11-27T01:12", "reel_moments", "gemini-3.8-flash"), "45994890556": ("2026-11-27T11:59", "reel_moments", "gemini-3.8-flash"),
    "45994894245": ("2026-11-27T11:59", "reel_moments", "gemini-3.8-flash"), "46087232692": ("2026-11-28T00:19", "reel_moments verify", "gemini-3.8-flash"),
    "46087235053": ("2026-11-28T00:19", "reel_moments verify", "gemini-3.8-flash"),
    "47293301972": ("2026-12-04T07:56", "reel_eval", "gemini-3.8-flash"), "47293910238": ("2026-12-04T08:01", "reel_eval", "gemini-3.8-flash"),
}
UNIDENTIFIED = {"45810134485": ("2026-11-26T11:23", "kitsuke_scene", "gemini-3.1-flash-image", "run cancelled: images may have been generated and billed before cancel; no OK lines in log"),
                "45825294883": ("2026-11-26T13:02", "kitsuke_scene", "gemini-3.1-flash-image", "run cancelled: same as above"),
                "45994834986": ("2026-11-27T11:58", "reel_moments", "gemini-3.8-flash", "run failed before any API call (git error); cost expected 0")}
FLASH_IN, FLASH_OUT, IMG_OUT = 0.75, 3.8, 60.0


def _text(z):
    return "".join(z.read(n).decode("utf-8", "replace") for n in z.namelist() if n.endswith(".txt") and "/" not in n)


def _row(date, run, module, model, i, o, units, kind, usd, tb, pb, status, note=""):
    return {"date_utc": date, "run_id": run, "project": "beauty_sns", "module": module, "model": model, "input_tokens": i, "output_tokens": o, "units": units, "unit_kind": kind,
            "est_yen": "" if usd is None else round(usd * USD_JPY, 2), "token_basis": tb, "price_basis": pb, "status": status, "note": note}


def build(zdir):
    rows = []
    for run, (date, module, model) in RUNS.items():
        txt = _text(zipfile.ZipFile(Path(zdir) / f"{run}.zip"))
        if module == "kitsuke_scene":
            for name, o in re.findall(r"OK (\S+\.png) \| seconds=[\d.]+ \| usage=\{'input_tokens': (\d+), 'output_tokens': (\d+)", txt) and [(m[0], (m[1], m[2])) for m in re.findall(r"OK (\S+\.png) \| seconds=[\d.]+ \| usage=\{'input_tokens': (\d+), 'output_tokens': (\d+)", txt)]:
                rows.append(_row(date, run, module, model, o[0], o[1], 1, "image", int(o[1]) * IMG_OUT / 1e6, "実測(ログのusage)", "USD60/1M出力トークン(produce.pyの定価コメント。請求未照合)", "推定", name))
        elif module == "kitsuke_motion":
            for i, t in re.findall(r"VIDEO OK .*?'total_tokens': (\d+), 'total_input_tokens': (\d+)", txt) and [(m[1], m[0]) for m in re.findall(r"VIDEO OK .*?'total_tokens': (\d+), 'total_input_tokens': (\d+)", txt)]:
                rows.append(_row(date, run, module, model, i, int(t) - int(i), 1, "video_5s", 0.07 * 5, "実測(ログのusage)", "基準USD0.07/秒x5秒(kitsuke_motion.pyのコメント。**単価は未確認**)。高側の感度: 出力トークンを画像並みUSD60/1Mで計算すると1本約USD1.76", "推定"))
            n400 = len(re.findall(r"HTTP 400 in", txt))
            if n400:
                rows.append(_row(date, run, module, model, "", "", n400, "rejected_calls", 0, "実測(HTTP400の回数)", "拒否・形式エラー(HTTP400)は課金なしと仮定(**未確認**)", "推定", "input blocked / invalid_request"))
        elif module == "kimono_refs":
            m = re.search(r"USAGE \{'tokens': \d+, 'in': (\d+), 'out': (\d+)", txt)
            i, o = int(m.group(1)), int(m.group(2))
            rows.append(_row(date, run, module, model, i, o, "", "tokens", i * FLASH_IN / 1e6 + o * FLASH_OUT / 1e6, "実測(ログのUSAGE)", "入力USD0.75/1M・出力USD3.8/1M(reel_momentsのログの費用行から逆算)", "推定", "着物写真の分類"))
        elif module.startswith("reel_moments"):
            m = re.search(r"est_cost_usd ([\d.]+)", txt) or re.search(r"total_cost_usd ([\d.]+)", txt)
            u = re.search(r"usage \{'prompt': (\d+), 'output': (\d+)", txt)
            rows.append(_row(date, run, module, model, u.group(1) if u else "", u.group(2) if u else "", "", "video_analysis", float(m.group(1)), "実測(ログのusage)" if u else "ログに費用行のみ", "ツール自身の費用行(価格表)。請求未照合", "推定"))
        elif module == "reel_eval":
            m = re.search(r"cost_usd['\"]?: ([\d.]+)", txt)
            rows.append(_row(date, run, module, model, "", "", 4, "videos(2回分は別run)", float(m.group(1)) if m else None, "実測(ツールの費用行)", "ツール自身の費用行(価格表)。請求未照合", "推定" if m else "未特定"))
    for run, (date, module, model, note) in UNIDENTIFIED.items():
        rows.append(_row(date, run, module, model, "", "", "", "", None, "", "", "未特定", note))
    return rows


if __name__ == "__main__":
    rows = build(sys.argv[1])
    with open(sys.argv[2], "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)
    print(len(rows), "rows")
