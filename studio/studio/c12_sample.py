"""C-12 listing sample: run the REAL delivery instruction on a FICTIONAL essay and save the unedited output (needs GEMINI_API_KEY; run in Actions).
Usage: python -m studio.c12_sample OUTDIR"""
import json
import sys
from pathlib import Path

from . import gemini

MODEL = "gemini-3.8-flash"
# Fictional essay (no real person/school). Deliberate typical weaknesses: vague experience, logic leap, one typo, mixed styles.
ESSAY = ("私は貴学の経済学部で地域経済を学びたいです。小さいころから、まちの商店街がにぎやかなのが好きでした。"
         "しかし最近は、シャッターを閉めたお店が増えてきたと感じます。商店街がさびれたのは、みんなが通販ばかり使うからだと思います。"
         "だから、通販を規制すれば商店街は元気になると確信しました。"
         "私は高校で、いろいろな活動に取り組んできました。その中で、人と協力することの大切さを学びました。この経験を、大学でもいかしたいと思っています。"
         "貴学のゼミでは地域の調査をすると知り、とても魅力を感じました。また、先生方の熱心な指導にも、大変ひかれました。"
         "入学後は経済の基礎をしっかり学び、将来は地域の役に立つ人になりたい。がんばります。")
ENTRY = ("あなたは受験書類の添削者です。次の志望理由書を、5観点(1)誤字脱字・文法 (2)論理の飛躍 (3)具体性の欠如 (4)志望先との整合 (5)文体の統一 で確認し、"
         "問題がある所だけを指摘してください。各指摘は『引用(原文のまま)』『理由』『直す方向』の3点で書きます。"
         "さらに、気になる箇所のうち数か所に限り、言い換えの例を示してください(言い換える量は全体の3分の1以内)。"
         "全文の書き直しや、そのまま提出できる文章は作らないでください。問題がない観点は『問題なし』と書き、無理に指摘を作らないでください。"
         "合否や能力の断定はしないでください。\n\n[志望理由書]\n{t}")
STD = ("あなたは受験書類の添削者です。次の志望理由書は、具体的な経験が書かれていません。書き手が自分の経験を思い出せるように、"
       "具体的なエピソードを引き出す質問を3つだけ作ってください。質問だけを番号つきで書き、答えの例や書き直しは書かないでください。\n\n[志望理由書]\n{t}")


def call(p):
    r = gemini.generate_content(MODEL, {"contents": [{"role": "user", "parts": [{"text": p}]}], "generationConfig": {"temperature": 0}})
    return gemini.text_of(r), gemini.usage(r)


def main(outdir):
    out = Path(outdir); out.mkdir(parents=True, exist_ok=True)
    e, u1 = call(ENTRY.format(t=ESSAY)); s, u2 = call(STD.format(t=ESSAY))
    json.dump({"model": MODEL, "essay": ESSAY, "essay_chars": len(ESSAY), "entry_prompt": ENTRY, "standard_prompt": STD,
               "entry_output": e, "standard_output": s, "usage": [u1, u2]}, open(out / "sample.json", "w"), ensure_ascii=False, indent=1)
    print(len(ESSAY), len(e), len(s), u1, u2)


if __name__ == "__main__":
    main(sys.argv[1])
