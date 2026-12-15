"""AI占い子: API呼び出しごとの費用台帳(PROTOCOL 9c ①)。呼び出しの直後に1行追記する。円は推定(単価の仮定: 入力$0.50/出力$3.00 /100万トークン、1ドル150円。実請求とは未照合)。"""
import csv, datetime, os
PRICE_IN, PRICE_OUT, USD_JPY = 0.50, 3.00, 150
def est_yen(tin, tout, tth): return round((tin * PRICE_IN + (tout + tth) * PRICE_OUT) / 1e6 * USD_JPY, 2)
def log_call(path, model, usage, note=""):
    new = not os.path.exists(path)
    with open(path, "a", newline="") as fh:
        w = csv.writer(fh)
        if new: w.writerow(["日時UTC", "モデル", "入力tokens(実測)", "出力tokens(実測)", "思考tokens(実測)", "推定円(中・推定)", "備考"])
        w.writerow([datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), model, usage["input_tokens"], usage["output_tokens"], usage["thought_tokens"],
                    est_yen(usage["input_tokens"], usage["output_tokens"], usage["thought_tokens"]), note])
