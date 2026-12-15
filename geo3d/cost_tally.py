"""Tally API usage recorded in geo3d artifacts (tokens as returned by providers; prices are ASSUMPTIONS, clearly labelled).
Usage: cost_tally.py > docs/projects/geo3d/COST_TALLY.md"""
import glob, json, os
JPY = 150.0
G_IN, G_OUT = 1.25, 10.0      # USD/1M tokens, ASSUMED for gemini-pro-latest (price table not held; thoughts billed as output)
C_IN, C_OUT, C_WS = 3.0, 15.0, 0.01   # USD/1M tokens (script_gen.PRICE list price for sonnet) and USD per web search, ASSUMED
rows = []; tot = {"g_in": 0, "g_out": 0, "c_in": 0, "c_out": 0, "c_ws": 0}
def g(label, u):
    if not u: return
    i, o = u.get("input_tokens", 0), u.get("output_tokens", 0) + u.get("thought_tokens", 0); tot["g_in"] += i; tot["g_out"] += o; rows.append((label, "Gemini", i, o, 0))
def c(label, u):
    if not u: return
    i, o, w = u.get("in", 0), u.get("out", 0), u.get("web_searches", 0); tot["c_in"] += i; tot["c_out"] += o; tot["c_ws"] += w; rows.append((label, "Claude", i, o, w))
def J(p):
    try: return json.load(open(p))
    except Exception: return None
for p in sorted(glob.glob("docs/projects/geo3d/data/g*/**/cost.json", recursive=True)):
    d = J(p)
    if d and d.get("provider") == "gemini":
        for k in ("script", "review", "revise"): g(f"{p.split('data/')[1]}:{k}", d.get(k))
for p in sorted(glob.glob("docs/projects/geo3d/data/g*_twovendor_*/loop_log.json")) + sorted(glob.glob("docs/projects/geo3d/data/g4_*/loop/loop_log.json")):
    for r in J(p) or []:
        g(f"{p.split('data/')[1]}:revise r{r['round']}", r.get("revise_usage"))
for p in sorted(glob.glob("docs/projects/geo3d/data/**/reviews.json", recursive=True)):
    d = J(p) or {}; g(f"{p.split('data/')[1]}:gemini review", d.get("gemini", {}).get("_usage")); c(f"{p.split('data/')[1]}:claude review", d.get("claude", {}).get("_usage"))
for p in ("docs/projects/geo3d/g1/claims_check.json",): d = J(p) or {}; g("g1/claims_check (gemini)", d.get("usage"))
for p in ("docs/projects/geo3d/g1/review_claude.json", "docs/projects/geo3d/g2/review_claude.json", "docs/projects/geo3d/g1/claims_claude.json"): d = J(p) or {}; c(p.split("geo3d/")[1], d.get("_usage"))
gu = tot["g_in"] * G_IN / 1e6 + tot["g_out"] * G_OUT / 1e6; cu = tot["c_in"] * C_IN / 1e6 + tot["c_out"] * C_OUT / 1e6 + tot["c_ws"] * C_WS
print("# geo3d API費用の集計(2026-12-07、親の訂正指示)")
print("**根拠の区別**: トークン数・検索回数=各artifactの記録(プロバイダの返却値、実測)/ 単価=**仮定**(Geminiは単価表なし→gemini 2.5 Pro級の$1.25入力/$10出力(思考込み)と仮定、Claudeは$3/$15+検索$0.01/回と仮定)/ 円=150円/ドル。**実請求は Gemini(Google AI Studio)とAnthropic Consoleで確認が必要(未確認)**。")
print("使っていないもの: 画像生成API(なし、地形は自作描画)、音声はVOICEVOX(無料・ローカル)、Actions(公開リポジトリ=無料枠の見込み、請求未確認)。")
print(f"\n| 区分 | 入力tok | 出力(+思考)tok | 検索 | 推定USD | 推定円 |\n|---|---|---|---|---|---|")
print(f"| Gemini 合計 | {tot['g_in']:,} | {tot['g_out']:,} | - | {gu:.2f} | {gu*JPY:.0f} |")
print(f"| Claude 合計 | {tot['c_in']:,} | {tot['c_out']:,} | {tot['c_ws']} | {cu:.2f} | {cu*JPY:.0f} |")
print(f"| **総計(推定)** | | | | **{gu+cu:.2f}** | **{(gu+cu)*JPY:.0f}** |")
print(f"\n月3,000円の上限に対する割合(推定): {(gu+cu)*JPY/3000*100:.0f}%。前回報告の『Claude評価一式 約300〜500円』『Gemini 数円〜数十円』との差は、本表が全ての記録を集計した値(前回は一部の概算)。")
print("\n## 明細\n| 項目 | ベンダー | 入力tok | 出力tok | 検索 |\n|---|---|---|---|---|")
for r in rows: print(f"| {r[0]} | {r[1]} | {r[2]:,} | {r[3]:,} | {r[4]} |")
json.dump({"gemini_usd": round(gu, 3), "claude_usd": round(cu, 3), "total_jpy": round((gu + cu) * JPY), "tokens": tot}, open("/tmp/geo3d_cost.json", "w"))
