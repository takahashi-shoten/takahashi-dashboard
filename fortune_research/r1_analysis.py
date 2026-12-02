"""R-1 分析(事前登録 PREREG_R1_2026-12-02.md のとおり。仕様の変更なし)。Usage: python3 r1_analysis.py DATADIR OUT.json"""
import json, sys, datetime as dt, collections, math, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from fortune_engine import sun_sign, ZODIAC
from scipy.stats import fisher_exact, chi2_contingency
J = dt.timezone(dt.timedelta(hours=9))
def load(g):
    rows = json.load(open(os.path.join(sys.argv[1], f"wd_{g}.json")))
    by = collections.defaultdict(set)
    for r in rows: by[r["p"]].add(r["dob"][:10])
    multi = sum(1 for v in by.values() if len(v) > 1)
    people = {p: next(iter(v)) for p, v in by.items() if len(v) == 1}
    cnt = collections.Counter()
    for d in people.values():
        y, m, dd = map(int, d.split("-")); cnt[sun_sign(dt.datetime(y, m, dd, 12, tzinfo=J))] += 1
    return cnt, len(people), multi
def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z*z/n; c = p + z*z/(2*n); a = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))
    return (c - a)/d, (c + a)/d
def compare(a, na, b, nb, label):
    ka, kb = a["獅子座"], b["獅子座"]
    _, p1 = fisher_exact([[ka, na-ka], [kb, nb-kb]], alternative="greater")
    tab = [[a[z] for z in ZODIAC], [b[z] for z in ZODIAC]]
    chi, p2, dof, _ = chi2_contingency(tab)
    v = math.sqrt(chi / ((na+nb) * 1))
    return {"比較": label, "n_a": na, "n_b": nb, "獅子座_a": ka, "獅子座_b": kb, "割合_a": round(ka/na, 4), "割合_b": round(kb/nb, 4),
            "割合の差": round(ka/na - kb/nb, 4), "CI95_a": [round(x, 4) for x in wilson(ka, na)], "CI95_b": [round(x, 4) for x in wilson(kb, nb)],
            "H1_fisher片側_p": round(p1, 4), "H2_chi2": round(chi, 2), "H2_df": dof, "H2_p": round(p2, 4), "H2_CramerV": round(v, 4)}
cA, nA, mA = load("actor"); cB, nB, mB = load("athlete"); cC, nC, mC = load("scientist")
out = {"分析人数": {"俳優": nA, "スポーツ選手": nB, "科学者": nC}, "複数DOBで除外": {"俳優": mA, "スポーツ選手": mB, "科学者": mC},
       "分布": {k: {z: c[z] for z in ZODIAC} for k, c in (("俳優", cA), ("スポーツ選手", cB), ("科学者", cC))},
       "主検定(俳優 vs スポーツ選手)": compare(cA, nA, cB, nB, "俳優 vs スポーツ選手"),
       "再現確認(俳優 vs 科学者。補正なし・記録のみ)": compare(cA, nA, cC, nC, "俳優 vs 科学者"), "alpha_bonferroni": 0.025}
m = out["主検定(俳優 vs スポーツ選手)"]
out["判定"] = {"H1": "この標本では支持" if m["H1_fisher片側_p"] < 0.025 else "支持されなかった", "H2": "この標本では支持" if m["H2_p"] < 0.025 else "支持されなかった"}
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=1); print(json.dumps(out, ensure_ascii=False, indent=1))
