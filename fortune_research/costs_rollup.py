"""AI占い子の費用台帳 costs.csv を、Actions実行ごとのトークン記録(data/*/eval_raw.json・personal_narratives.json、および今後の api_calls.csv)から再集計する。
トークン数=実測(APIの応答)。円=推定(単価は未確認のため、低・中・高の3つの仮定。thinkingは出力として計上)。実請求との照合は親(Gemini残高)。Usage: python3 costs_rollup.py"""
import csv, json, glob, os
USD_JPY = 150
PRICE = {"低": (0.30, 2.50), "中": (0.50, 3.00), "高": (2.00, 12.00)}  # (入力, 出力) USD/100万トークン。仮定。『高』はPro級の上限の仮定
RUNS = {  # run_id: (UTC, 作業)
 "47294498884": ("2026-12-04T08:05:21Z", "買い手目線の採点 第1ラウンド(v1 v2)"), "47295193835": ("2026-12-04T08:10:12Z", "第2ラウンド(v1 v2 v3)"), "47296260049": ("2026-12-04T08:17:36Z", "第3ラウンド(v1 v3 v4)"),
 "47297534969": ("2026-12-04T08:26:21Z", "個別レポート解説生成(1回目)"), "47298050791": ("2026-12-04T08:29:59Z", "個別レポート解説生成(2回目)"), "47298357873": ("2026-12-04T08:31:59Z", "第4ラウンド(個別対静的v4)"), "47299052265": ("2026-12-04T08:36:44Z", "第5ラウンド(個別対静的v4・改良)")}
base = os.path.join(os.path.dirname(__file__), "..", "docs", "projects", "fortune_ai")
rows = []
for rid, (ts, note) in RUNS.items():
    for pat in (f"data/eval_{rid}/eval_raw.json", f"data/personal_{rid}/personal_narratives.json"):
        f = os.path.join(base, pat)
        if os.path.exists(f):
            t = json.load(open(f))["tokens"]; rows.append((ts, note, rid, "gemini-3.8-flash", t["in"], t["out"], t["thought"]))
def yen(tin, tout, tth, k): pi, po = PRICE[k]; return round((tin * pi + (tout + tth) * po) / 1e6 * USD_JPY, 1)
out = os.path.join(base, "costs.csv")
with open(out, "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["日時UTC", "作業", "actions_run_id", "モデル", "入力tokens(実測)", "出力tokens(実測)", "思考tokens(実測)", "推定円_低(推定)", "推定円_中(推定)", "推定円_高(推定)", "備考"])
    tot = [0, 0, 0, 0.0, 0.0, 0.0]
    for r in rows:
        lo, mid, hi = (yen(r[4], r[5], r[6], k) for k in ("低", "中", "高")); w.writerow(list(r) + [lo, mid, hi, "Actions実行1回の合計(呼び出し単位のログは、今後 api_calls.csv)"])
        tot = [tot[0] + r[4], tot[1] + r[5], tot[2] + r[6], tot[3] + lo, tot[4] + mid, tot[5] + hi]
    w.writerow(["合計", "", f"{len(rows)}実行", "", tot[0], tot[1], tot[2], round(tot[3], 1), round(tot[4], 1), round(tot[5], 1), "円は単価の仮定(低: 入力$0.30/出力$2.50、中: $0.50/$3.00、高: $2.00/$12.00 /100万トークン、1ドル150円)。実請求との照合は未確認"])
print(len(rows), "runs", tot)
