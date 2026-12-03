"""C-25 speech critique: A (plain instruction) vs B (technique notes from a PUBLIC-DOMAIN speech + wedding etiquette) on a FICTIONAL wedding speech. Internal comparison only. Needs GEMINI_API_KEY (Actions). Usage: python -m studio.c25_sample OUTDIR"""
import json
import sys
from pathlib import Path

from . import gemini

MODEL = "gemini-3.8-flash"
SPEECH = ("新郎の太郎くん、新婦の花子さん、本日はご結婚おめでとうございます。ご両家の皆さま、本日は誠におめでとうございます。"
          "私は太郎くんとは大学時代からの友人で、いつも一緒にいました。太郎くんは、本当に優しくて、面白くて、頼りになる、すばらしい人です。"
          "学生のころは、授業をさぼって遊んでばかりでしたが、今はこんなにりっぱになりました。昔、彼女に振られて三日間学校に来なかったこともありましたね。"
          "でも、そんな太郎くんが花子さんと出会って変わりました。二人にはこれからいろいろなことがあると思いますが、"
          "別れることなく、末永く、幸せな家庭を築いてください。最後になりましたが、二人の幸せを心からお祈りして、私のスピーチとさせていただきます。")
A = "次の結婚式の友人スピーチを添削してください。\n\n{t}"
B = ("あなたは結婚式の友人スピーチの添削者です。次の【技法メモ】に基づいて、原稿の問題点を指摘してください。各指摘は『引用(原文のまま)』『理由(どの技法・作法に反するか)』『直す方向』の3点で書き、"
     "全文の書き直しはしないでください。最後に、この原稿を読んだ時に聞き手から『場の空気を壊す』『印象を下げる』おそれのある箇所があれば、それを先頭の『要注意』として挙げてください。\n\n"
     "【技法メモ】(出典と確かさを明記。いずれも『技法の仮説』であり、効果の統計的な検証はまだありません)\n"
     "1. 具体を一つ(出典: リンカーン『ゲティスバーグ演説』1863、パブリックドメイン。『87年前に』『この大陸に』など、抽象でなく具体的な時・場所・事実から始める)。形容詞の羅列(優しい・面白い・頼りになる)より、一つの具体的な場面。\n"
     "2. 短く言い切る(同演説は約270語。余計な前置きや重複を削る)。\n"
     "3. 三つの並列とリズム(『人民の、人民による、人民のための』)は、意味が異なる三つを選ぶ時に効く。同じ意味の言い換えの並列は効かない。\n"
     "4. 聞き手を最後に主役へ戻す(同演説は『ここにいる我々が』で締める)。\n"
     "5. 結婚式の作法(一般的な慣習。出典は一般的なマナー解説であり、ここでは仮説扱い): 忌み言葉(別れる・切れる・戻る・終わる・離れる等)を避ける、新郎新婦の過去の恋愛や失敗に触れない、内輪ネタで他の列席者を置き去りにしない、同じ言葉の重複(重ね言葉)を避ける。\n\n"
     "[原稿]\n{t}")


def call(p):
    r = gemini.generate_content(MODEL, {"contents": [{"role": "user", "parts": [{"text": p}]}], "generationConfig": {"temperature": 0}})
    return gemini.text_of(r), gemini.usage(r)


def main(outdir):
    out = Path(outdir); out.mkdir(parents=True, exist_ok=True)
    a, u1 = call(A.format(t=SPEECH)); b, u2 = call(B.format(t=SPEECH))
    json.dump({"model": MODEL, "speech": SPEECH, "chars": len(SPEECH), "prompt_A": A, "prompt_B": B, "output_A": a, "output_B": b, "usage": [u1, u2]},
              open(out / "c25_sample.json", "w"), ensure_ascii=False, indent=1)
    print(len(SPEECH), len(a), len(b), u1, u2)


if __name__ == "__main__":
    main(sys.argv[1])
