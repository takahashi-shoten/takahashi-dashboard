"""AI占い子: 商品v1/v2の買い手目線の採点(Gemini。事前登録 docs/projects/fortune_ai/research/PREREG_EVAL_V1V2_2026-12-04.md)。Usage: python -m studio.fortune_eval OUTDIR"""
import json, re, sys
from pathlib import Path
from . import gemini
from .fortune_costs import log_call
MODEL = "gemini-3.8-flash"
ROOT = Path(__file__).resolve().parents[2] / "products" / "year2027"
DATES = {"牡羊座":"3/21〜4/19頃","蟹座":"6/22〜7/22頃","魚座":"2/19〜3/20頃","牡牛座":"4/20〜5/20頃","双子座":"5/21〜6/21頃","獅子座":"7/23〜8/22頃","乙女座":"8/23〜9/22頃","天秤座":"9/23〜10/23頃","蠍座":"10/24〜11/22頃","射手座":"11/23〜12/21頃","山羊座":"12/22〜1/19頃","水瓶座":"1/20〜2/18頃"}
ORDER = ["牡羊座","牡牛座","双子座","蟹座","獅子座","乙女座","天秤座","蠍座","射手座","山羊座","水瓶座","魚座"]
PERSONAS = [("牡羊座", 28), ("蟹座", 36), ("魚座", 44)]
INTEREST = {"牡羊座": "恋愛", "蟹座": "仕事", "魚座": "お金"}
SAMPLES = Path(__file__).resolve().parents[2] / "products" / "personal" / "samples"
def persona_text(version, sign):
    if version == "pers": return (SAMPLES / f"personal_{sign}_{INTEREST[sign]}.txt").read_text()
    t = (ROOT / f"text_{version}.txt").read_text()
    heads = [t.find(f"{s}({DATES[s]})の2027年") for s in ORDER]
    i = ORDER.index(sign); start = heads[i]
    end = heads[i + 1] if i + 1 < len(ORDER) else t.find("研究の記録:星座と職業")
    common_end = heads[0]
    return t[:common_end] + "\n\n" + t[start:end]
def call(prompt, temperature=0.5):
    body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}], "generationConfig": {"temperature": temperature, "responseMimeType": "application/json"}}
    r = gemini.generate_content(MODEL, body); return gemini.text_of(r), gemini.usage(r)
def parse(s):
    m = re.search(r"\{.*\}", s, re.S); return json.loads(m.group(0)) if m else {"parse_error": s[:300]}
ABS = """あなたは{sign}の{age}歳の日本人で、占いにはときどき興味がある程度です。特に知りたいのは『{interest}』です。ネットで『2027年の傾向レポート(PDF・AIが作成・¥1,000)』を見つけ、購入前に中身(PDFの本文)を確認しています。厳しめに、正直に採点してください。
採点(各1〜5の整数。5が最良。ただし『不安を煽られた』は5が最悪=煽られた): 価値を感じる / 具体性(何をすればよいか分かる) / 個別性(自分向けと感じる) / 読みやすさ / 千円に見合う / 不安を煽られた / AI明示への納得。
JSONのみで出力: {{"価値":n,"具体性":n,"個別性":n,"読みやすさ":n,"千円に見合う":n,"不安を煽られた":n,"AI明示への納得":n,"買う":true/false,"不満点":["最大3つ"],"良い点":["最大2つ"]}}
--- 内容 ---
{text}"""
PAIR = """あなたは{sign}の{age}歳の日本人で、占いにはときどき興味がある程度です。特に知りたいのは『{interest}』です。同じタイトルの2つのPDF(A・B。いずれもAIが作成、¥1,000)の本文を比べます。どちらに¥1,000を払う価値があるか、正直に選んでください。
JSONのみで出力: {{"選択":"A"か"B","理由":"80字以内"}}
=== A ===
{a}
=== B ===
{b}"""
def main(outdir):
    out = Path(outdir); out.mkdir(parents=True, exist_ok=True); res = {"abs": [], "pair": [], "tokens": {"in": 0, "out": 0, "thought": 0}}
    def tally(u):
        log_call(str(out / "api_calls.csv"), MODEL, u, "fortune_eval")
        res["tokens"]["in"] += u["input_tokens"]; res["tokens"]["out"] += u["output_tokens"]; res["tokens"]["thought"] += u["thought_tokens"]
    import os
    VERS = os.environ.get("EVAL_VERSIONS", "v1,v2").split(","); PAIRS = [tuple(x.split("-")) for x in os.environ.get("EVAL_PAIRS", "v1-v2").split(",")]
    for sign, age in PERSONAS:
        for v in VERS:
            for rep in (1, 2):
                s, u = call(ABS.format(sign=sign, age=age, interest=INTEREST[sign], text=persona_text(v, sign))); tally(u)
                res["abs"].append({"persona": sign, "version": v, "rep": rep, "chars": len(persona_text(v, sign)), "raw": parse(s)})
        for pr in PAIRS:
          for order in (pr, pr[::-1]):
              s, u = call(PAIR.format(sign=sign, age=age, interest=INTEREST[sign], a=persona_text(order[0], sign), b=persona_text(order[1], sign))); tally(u)
              ans = parse(s); pick = ans.get("選択"); chosen = order[0] if pick == "A" else order[1] if pick == "B" else None
              res["pair"].append({"persona": sign, "A": order[0], "B": order[1], "chosen": chosen, "raw": ans})
    (out / "eval_raw.json").write_text(json.dumps(res, ensure_ascii=False, indent=1)); print(json.dumps(res["tokens"]))
if __name__ == "__main__": main(sys.argv[1])
# eval round 5 trigger 2026-12-04T08:36:39Z
