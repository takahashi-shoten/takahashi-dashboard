"""個別レポート(生年月日・関心で内容が変わる)PDF生成。入力はメモリ上でのみ扱い、保存・ログ出力しない(納品用PDFの出力先は呼び出し側が決める)。
Usage(テスト用): python3 build_personal.py NARRATIVES.json OUTDIR"""
import sys, os, json, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from fortune_engine.ephemeris2027 import year_events
from fortune_engine.personal import profile, birthday_2027_moon
from fortune_engine.engine import ZODIAC
from products.year2027.content import SIGNS, DATES, JUP, SAT, HOUSE
from products.year2027.content2 import ACT, STRONG, ELEMENT, EL
from products.year2027.content3 import ACT2, ACT3
from products.year2027.content3 import STORY
from products.year2027.content4 import LETTER
from products.personal.texts import MOON, MERCURY, VENUS, MARS, LP, THEME_PLANETS, THEME_HOUSES, ACT_I, VENUS_MONEY
from products.year2027.content import LOVE, WORK, MONEY
FD = os.environ.get("JP_FONT_DIR", "/tmp/fonts")
pdfmetrics.registerFont(TTFont("NotoJP", f"{FD}/NotoSansJP-Regular.ttf")); pdfmetrics.registerFont(TTFont("NotoJP-B", f"{FD}/NotoSansJP-Bold.ttf"))
registerFontFamily("NotoJP", normal="NotoJP", bold="NotoJP-B", italic="NotoJP", boldItalic="NotoJP-B")
F = "NotoJP"
def S(n, size, **k): return ParagraphStyle(n, fontName=F, fontSize=size, leading=size * 1.7, wordWrap="CJK", **k)
H0, H1, H2, B, SM = S("h0", 24, textColor=colors.HexColor("#2b2d6e"), alignment=1), S("h1", 16, textColor=colors.HexColor("#2b2d6e"), spaceAfter=6), S("h2", 12, textColor=colors.HexColor("#3b3f9a"), spaceBefore=8, spaceAfter=3), S("b", 10.5), S("sm", 8.5, textColor=colors.HexColor("#555555"))
EV = year_events(2027)
def house(sign, base): return (ZODIAC.index(sign) - ZODIAC.index(base)) % 12 + 1
def P(t, st=B): return Paragraph(t, st)
def tbl(rows, widths, head=True):
    t = Table([[Paragraph(str(c), SM) for c in r] for r in rows], colWidths=widths, repeatRows=1 if head else 0)
    t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#e6e8f8")), ("GRID", (0,0), (-1,-1), 0.25, colors.HexColor("#bbbbbb")), ("VALIGN", (0,0), (-1,-1), "TOP"), ("TOPPADDING", (0,0), (-1,-1), 2), ("BOTTOMPADDING", (0,0), (-1,-1), 2)]))
    return t
def build(nick, ymd, interest, narrative, out, hhmm=None):
    y, m, d = ymd; prof = profile(y, m, d, *(hhmm or (None, None))); sun = prof["太陽"]; hs = house
    jA, jB, sat = EV["木星の期首星座"], EV["木星の星座移動"][0]["へ"], EV["土星の期首星座"]; JD = EV["木星の星座移動"][0]["日"][5:].replace("-", "/")
    h1, h2, hsat = hs(jA, sun), hs(jB, sun), hs(sat, sun); bm = birthday_2027_moon(m, d)
    moon_txt = MOON[prof["月"]] if not prof["moon_uncertain"] else "月星座は出生時刻で変わる日です(" + "または".join(prof["moon_candidates"]) + ")。時刻が分かれば正確に計算できます。参考として" + prof["moon_candidates"][0] + "の読みを示します:" + MOON[prof["moon_candidates"][0]]
    st = [Spacer(1, 40*mm), P(f"{nick}さんのための<br/>2027年 傾向レポート", H0), Spacer(1, 6*mm), P(f"生年月日 {y}年{m}月{d}日 / 関心:{interest}", S("c", 11, alignment=1)), Spacer(1, 14*mm),
          P("<b>このレポートはAI(人工知能)が作成しました。</b>人間の占い師の鑑定ではありません。霊視・霊能力・祈祷は行っていません。", S("c2", 11, alignment=1)), Spacer(1, 5*mm),
          P("惑星の位置・日付は天文計算ライブラリ(ephem)で、あなたの生年月日から算出した計算値です。解釈は占星術の伝統的な象意にもとづく読み物で、当たること・起こることを保証しません。", S("c3", 9.5, alignment=1, textColor=colors.HexColor("#444444"))), PageBreak()]
    st += [P(f"{nick}さんへ", H1), P(LETTER[sun], S("ltr", 11, textColor=colors.HexColor("#3b3f9a"), leftIndent=6, borderPadding=6)), Spacer(1, 3*mm),
           P(f"総合解説(関心:{interest})", H2), P(narrative), P("※この解説文はAIが、下の計算結果だけをもとに書き、禁止表現・事実との照合を自動で点検しています。", SM), Spacer(1, 2*mm),
           P("あなたの星のプロフィール(生年月日から計算)", H2),
           tbl([["天体", "星座", "伝統的な読み"], ["太陽(基本の性格)", sun, f"{STRONG[sun][0]}が強み。つまずきやすい点:{STRONG[sun][1]}。"], ["月(心の安心)", prof["月"] if not prof["moon_uncertain"] else "または".join(prof["moon_candidates"]), moon_txt],
                ["水星(話し方・考え方)", prof["水星"], MERCURY[prof["水星"]]], ["金星(愛情・好み)", prof["金星"], VENUS[prof["金星"]]], ["火星(行動の仕方)", prof["火星"], MARS[prof["火星"]]], ["数秘ライフパス", str(prof["lp"]), LP[prof["lp"]]]], [34*mm, 22*mm, 110*mm]),
           P("天体の位置は、独立した別の天文計算ライブラリ(astropy)でも検算し、1,050件で星座が一致しています。出生時刻が不明な場合、月星座は当日中に変わることがあります。", SM), PageBreak()]
    tp = THEME_PLANETS[interest]; pm = {"太陽": sun, "月": prof["月"], "水星": prof["水星"], "金星": prof["金星"], "火星": prof["火星"]}; rd = {"太陽": f"{STRONG[sun][0]}が強みとされます。", "月": MOON[prof["月"]], "水星": MERCURY[prof["水星"]], "金星": (VENUS_MONEY if interest == "お金" else VENUS)[prof["金星"]], "火星": MARS[prof["火星"]]}
    st += [P(f"あなたの『{interest}』を、星で読むと", H1)] + [P(f"・{pn}({pm[pn]}):{rd[pn]}") for pn in tp]
    hint = {"恋愛": LOVE, "仕事": WORK, "お金": MONEY}[interest][sun]; st += [P(f"{interest}のヒント({sun}の傾向から):{hint}")]
    hh = THEME_HOUSES[interest]; wins = [f"{x['日時JST'][5:10].replace('-','/')}{x['種類']}" for x in EV["新月満月"] if hs(x["月の星座"], sun) in hh]
    st += [P(f"{interest}の見どころ日(新月・満月があなたの{'・'.join(str(h)+'番目' for h in hh)}の領域で起こる日)", H2), P("、".join(wins) if wins else "該当なし"), P("新月は『小さく始める目安』、満月は『区切り・見直しの目安』という伝統的な読みです。", SM),
           P(f"{y}年生まれのあなたの2027年", H1), P(f"木星 ― 1月〜{JD}:{h1}番目の領域({HOUSE[h1]})", H2), P(JUP[h1]), P(f"木星 ― {JD}〜12月:{h2}番目の領域({HOUSE[h2]})", H2), P(JUP[h2]),
           P(f"土星 ― 通年:{hsat}番目の領域({HOUSE[hsat]})", H2), P(SAT[hsat]), P("あなたの2027年の物語", H2), P(STORY[sun]),
           P("誕生日の月", H2), P(f"2027年の誕生日({m}月{d}日)の月は{bm['月の星座']}にあり、{bm['位相']}頃です。誕生日は、1年の自分を振り返り、小さな目標を決めるのに向く日、というのが伝統的な読みです。"), PageBreak()]
    rows = [["新月", "あなたの領域", "小さく始めるなら(提案)", "満月(見直し)"]]; seen = {}; ms = EV["新月満月"]
    for i, mo in enumerate(ms):
        if mo["種類"] != "新月": continue
        h = hs(mo["月の星座"], sun); n = seen.get(h, 0); seen[h] = n + 1
        nxt = next((x for x in ms[i + 1:] if x["種類"] == "満月"), None)
        rows.append([mo["日時JST"][5:10].replace("-", "/"), f"{h}番目:{HOUSE[h].split('・')[0]}", ACT_I[interest][h][n % 2], f"{nxt['日時JST'][5:10].replace('-','/')}:{HOUSE[hs(nxt['月の星座'], sun)].split('・')[0]}" if nxt else "―"])
    st += [P("月ごとの小さな行動(提案)", H1), tbl(rows, [16*mm, 34*mm, 84*mm, 32*mm]), Spacer(1, 4*mm),
           P("個人情報の取り扱い", H2), P("入力された生年月日・関心は、このレポートの作成にのみ使い、納品後に削除します。公開の場所には保存しません。"),
           P("ご利用について", H2), P("医療・法律・投資の助言ではありません。大きな決断は、ご自身の状況と専門家の意見を優先してください。個人の私的な利用の範囲でお使いください。ご不明な点は、購入したサービスのメッセージ機能からご連絡ください。"), P("作成: AI / 天体計算: ephem / 検算: astropy / 版: 2026年12月版", SM)]
    def footer(c, doc):
        c.saveState(); c.setFont(F, 8); c.setFillColor(colors.HexColor("#777777")); c.drawCentredString(A4[0]/2, 10*mm, f"{nick}さんのための2027年 傾向レポート ― AIが作成した読み物です ― {doc.page}"); c.restoreState()
    SimpleDocTemplate(out, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm, topMargin=18*mm, bottomMargin=18*mm, title=f"{nick}さんのための2027年 傾向レポート", author="AI").build(st, onFirstPage=footer, onLaterPages=footer)
if __name__ == "__main__":
    data = json.load(open(sys.argv[1])); od = sys.argv[2]; os.makedirs(od, exist_ok=True)
    for c in data["cases"]:
        y, m, d = map(int, c["birth"].split("-")); t0 = time.time(); out = os.path.join(od, f"personal_{c['profile']['太陽']}_{c['interest']}.pdf")
        build(c["nick"], (y, m, d), c["interest"], c["narrative"], out); print(out, round(time.time() - t0, 2), "s")
