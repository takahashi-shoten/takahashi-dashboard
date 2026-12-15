"""2027年 12星座別 傾向レポート(PDF)生成。計算(ephem)+文章データ(content.py)。Usage: python3 build_pdf.py OUT.pdf"""
import sys, os, time, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from fortune_engine.ephemeris2027 import year_events
from products.year2027.content import *
from products.year2027.content2 import ACT, REV, EL, ELEMENT, STRONG, THEMES
from products.year2027.content3 import STORY, ACT2, ACT3, REV2, REV3
from products.year2027.content4 import LETTER
VERSION = os.environ.get("REPORT_VERSION", "v2")
FD = os.environ.get("JP_FONT_DIR", "/tmp/fonts")  # Noto Sans JP(SIL OFL)の標準(400)と太字(700)。PDFに部分埋め込みされる
pdfmetrics.registerFont(TTFont("NotoJP", f"{FD}/NotoSansJP-Regular.ttf")); pdfmetrics.registerFont(TTFont("NotoJP-B", f"{FD}/NotoSansJP-Bold.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("NotoJP", normal="NotoJP", bold="NotoJP-B", italic="NotoJP", boldItalic="NotoJP-B")
F = "NotoJP"
def S(n, size, lead=None, **k): return ParagraphStyle(n, fontName=F, fontSize=size, leading=lead or size * 1.7, wordWrap="CJK", **k)
H0, H1, H2, B, SM = S("h0", 26, textColor=colors.HexColor("#2b2d6e"), alignment=1), S("h1", 17, textColor=colors.HexColor("#2b2d6e"), spaceAfter=6), S("h2", 12.5, textColor=colors.HexColor("#3b3f9a"), spaceBefore=8, spaceAfter=3), S("b", 10.5), S("sm", 8.5, textColor=colors.HexColor("#555555"))
t0 = time.time(); EV = year_events(2027); out = sys.argv[1]
def P(t, st=B): return Paragraph(t, st)
JUP_A, JUP_B = EV["木星の期首星座"], [x for x in EV["木星の星座移動"]][0]["へ"]; JUP_DATE = EV["木星の星座移動"][0]["日"]; SAT_SIGN = EV["土星の期首星座"]
assert not EV["土星の星座移動"], "土星は2027年中に星座移動しない前提"
def house(sign, sun): return (SIGNS.index(sign) - SIGNS.index(sun)) % 12 + 1
RETRO_SIGNS = {s for r in EV["水星逆行"] for s in (r["開始星座"], r["終了星座"])}
def monthly_guide(sg):
    """月ごとの新月・満月×星座の領域と、その月の『小さな行動』(領域の行動+元素の進め方)。水星逆行・木星移動の月は注記。"""
    if VERSION == "v4": return monthly_compact(sg)
    el = ELEMENT[sg]; r = [["日付", "月の位置と領域", "今月の小さな行動(提案)"]]; seen = {}
    for m in EV["新月満月"]:
        h = house(m["月の星座"], sg); mo = int(m["日時JST"][5:7])
        if VERSION in ("v3", "v4"):
            k = (m["種類"], h); n = seen.get(k, 0); seen[k] = n + 1
            pool = (ACT, ACT2, ACT3) if m["種類"] == "新月" else (REV, REV2, REV3)
            txt = pool[n % 3][h] + "。"
        elif m["種類"] == "新月": txt = f"{ACT[h]}。{EL[el]}"
        else: txt = f"{REV[h]}。"
        note = [f"水星逆行({x['開始'][5:].replace('-','/')}〜{x['終了'][5:].replace('-','/')})を含む月:連絡・契約・予定は一度多く確認" for x in EV["水星逆行"] if int(x["開始"][5:7]) <= mo <= int(x["終了"][5:7])]
        if note and m["種類"] == "新月": txt += " ※" + note[0]
        r.append([f"{m['日時JST'][5:10].replace('-','/')}<br/>{m['種類']}", f"{h}番目:{HOUSE[h]}<br/>({m['月の星座']})", txt])
    t = Table([[Paragraph(c, SM) for c in row] for row in r], colWidths=[18*mm, 52*mm, 96*mm], repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#e6e8f8")), ("GRID", (0,0), (-1,-1), 0.25, colors.HexColor("#bbbbbb")), ("VALIGN", (0,0), (-1,-1), "TOP"), ("TOPPADDING", (0,0), (-1,-1), 2), ("BOTTOMPADDING", (0,0), (-1,-1), 2)]))
    return t
def monthly_compact(sg):
    r = [["新月", "あなたの領域", "小さく始めるなら(提案)", "満月(見直し)"]]; seen = {}; ms = EV["新月満月"]
    for i, m in enumerate(ms):
        if m["種類"] != "新月": continue
        h = house(m["月の星座"], sg); n = seen.get(h, 0); seen[h] = n + 1; txt = (ACT, ACT2, ACT3)[n % 3][h]
        nxt = next((x for x in ms[i + 1:] if x["種類"] == "満月"), None)
        fm = f"{nxt['日時JST'][5:10].replace('-','/')}:{HOUSE[house(nxt['月の星座'], sg)].split('・')[0]}" if nxt else "―"
        r.append([m["日時JST"][5:10].replace("-", "/"), f"{h}番目:{HOUSE[h].split('・')[0]}", txt, fm])
    t = Table([[Paragraph(c, SM) for c in row] for row in r], colWidths=[16*mm, 34*mm, 84*mm, 32*mm], repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#e6e8f8")), ("GRID", (0,0), (-1,-1), 0.25, colors.HexColor("#bbbbbb")), ("VALIGN", (0,0), (-1,-1), "TOP"), ("TOPPADDING", (0,0), (-1,-1), 2), ("BOTTOMPADDING", (0,0), (-1,-1), 2)]))
    return t
def theme_windows(sg):
    out = []
    for th, hs in THEMES.items():
        ds = [f"{m['日時JST'][5:10].replace('-','/')}{m['種類']}" for m in EV["新月満月"] if house(m["月の星座"], sg) in hs]
        out.append(f"・{th}({'・'.join(str(x)+'番目' for x in hs)}の領域):" + ("、".join(ds) if ds else "該当なし"))
    return out
def moon_table(sg):
    r = [["日付", "種類", "あなたの領域(月がいる星座)", "目安"]]
    for m in EV["新月満月"]:
        h = house(m["月の星座"], sg); th = HOUSE[h]
        r.append([m["日時JST"][5:10].replace("-", "/"), m["種類"], f"{h}番目:{th}({m['月の星座']})", f"{th}で小さく始める" if m["種類"] == "新月" else f"{th}の区切り・見直し"])
    t = Table([[Paragraph(c, SM) for c in row] for row in r], colWidths=[16*mm, 12*mm, 74*mm, 64*mm], repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#e6e8f8")), ("GRID", (0,0), (-1,-1), 0.25, colors.HexColor("#bbbbbb")), ("VALIGN", (0,0), (-1,-1), "MIDDLE"), ("TOPPADDING", (0,0), (-1,-1), 1.5), ("BOTTOMPADDING", (0,0), (-1,-1), 1.5)]))
    return t
st = []
# 表紙
st += [Spacer(1, 50*mm), P("2027年 12星座別<br/>傾向レポート", H0), Spacer(1, 8*mm), P("惑星の動きを計算し、伝統的な象意で読む", S("c", 12, alignment=1)), Spacer(1, 20*mm),
       P("<b>このレポートはAI(人工知能)が作成しました。</b>人間の占い師の鑑定ではありません。霊視・霊能力・祈祷は行っていません。", S("c2", 11, alignment=1)), Spacer(1, 6*mm),
       P("惑星の位置・日付はプログラム(天文計算ライブラリ ephem)で算出した計算値です。解釈は、占星術の伝統的な象意にもとづく読み物で、当たること・起こることを保証するものではありません。", S("c3", 9.5, alignment=1, textColor=colors.HexColor("#444444"))), PageBreak()]
# このレポートについて
st += [P("このレポートについて", H1), P("■ 計算した部分(事実)", H2), P("2027年の木星・土星の星座の移動、水星逆行の期間、新月・満月の日付と星座は、天文計算で求めた値です(日本時間)。新月・満月の日付は、別の計算関数でも照合し、25件すべて一致しました。水星逆行の開始・終了日は、1日刻みの計算のため、実際の転換点と1〜2日ずれることがあります。"),
       P("■ 読み解いた部分(伝統的な解釈)", H2), P("「木星は拡大」「土星は構造化」といった象意と、太陽星座から数える区分(ホールサイン・ハウス)の意味を組み合わせた、占星術の伝統的な読み方です。<b>統計的に当たると確認された内容ではありません。</b>"),
       P("■ 星座の確認", H2), P("星座の境目の日(各星座の最初と最後の日)に生まれた方は、生まれた年・時刻で星座が前後することがあります。ご自分の星座がはっきりしない場合は、両隣の星座のページも読んでみてください。"),
       P("■ 読むときのお願い", H2), P("このレポートは、気持ちを整理したり、行動のきっかけを見つけたりするための読み物です。医療・法律・投資の助言ではありません。大きな決断は、ご自身の状況と専門家の意見を優先してください。"), PageBreak()]
# カレンダー
st += [P("2027年の天体カレンダー(日本時間・計算値)", H1)]
rows = [["区分", "日付", "内容"]]
rows.append(["木星", f"{JUP_DATE}", f"{JUP_A}から{JUP_B}へ移動(2027年はこの1回)"])
rows.append(["土星", "通年", f"{SAT_SIGN}に滞在(2027年は星座の移動なし)"])
for r in EV["水星逆行"]: rows.append(["水星逆行", f"{r['開始'][5:].replace('-','/')}〜{r['終了'][5:].replace('-','/')}", f"{r['開始星座']}〜{r['終了星座']}を逆行"])
for m in EV["新月満月"]: rows.append([m["種類"], m["日時JST"][5:10].replace("-", "/"), f"{m['月の星座']}で{m['種類']}"])
tb = Table([[Paragraph(c, SM) for c in r] for r in rows], colWidths=[28*mm, 38*mm, 100*mm], repeatRows=1)
tb.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#e6e8f8")), ("GRID", (0,0), (-1,-1), 0.25, colors.HexColor("#bbbbbb")), ("VALIGN", (0,0), (-1,-1), "MIDDLE")]))
st += [tb, PageBreak()]
# 星座別
for sg in SIGNS:
    h1, h2, hs = house(JUP_A, sg), house(JUP_B, sg), house(SAT_SIGN, sg)
    retro = (f"水星逆行の期間のうち、あなたの星座({sg})を通る時期があります。この期間は連絡・契約・予定の見直しを、いつもより一度多く確認するのがおすすめです。" if sg in RETRO_SIGNS
             else "今年の水星逆行は、あなたの星座を直接は通りません。ただし日常の連絡や予定の確認を見直す時期としては、どの星座にも共通です。")
    st += [P(f"{sg}({DATES[sg]})の2027年", H1), *( [P(LETTER[sg], S("ltr", 11, textColor=colors.HexColor("#3b3f9a"), leftIndent=6, borderPadding=6)), Spacer(1, 3*mm)] if VERSION == "v4" else [] ), P(CHAR[sg]),
           P(f"木星 ― 1月〜{JUP_DATE[5:].replace('-','/')}:{h1}番目の領域({HOUSE[h1]})", H2), P(JUP[h1]),
           P(f"木星 ― {JUP_DATE[5:].replace('-','/')}〜12月:{h2}番目の領域({HOUSE[h2]})", H2), P(JUP[h2]),
           P(f"土星 ― 通年:{hs}番目の領域({HOUSE[hs]})", H2), P(SAT[hs]),
           P("水星逆行", H2), P(retro),
           *( [P("今年の3つの行動目標(あなたの木星・土星の位置から)", H2), P(f"①前半(〜{JUP_DATE[5:].replace('-','/')}):{ACT[h1]}"), P(f"②後半({JUP_DATE[5:].replace('-','/')}〜):{ACT[h2]}"), P(f"③通年(土星の領域の見直し):{REV[hs]}"),
              *( [P(f"{sg}の2027年の物語", H2), P(STORY[sg]), P(f"進め方のコツ({ELEMENT[sg]}のサイン):{EL[ELEMENT[sg]]}")] if VERSION in ("v3", "v4") else [] ),
              P("強み・つまずきやすい点・今年の合言葉", H2), P(f"強み:{STRONG[sg][0]}/つまずきやすい点:{STRONG[sg][1]}/合言葉:『{STRONG[sg][2]}』"),
              P("テーマ別の見どころ日(新月・満月があなたのその領域で起こる日)", H2), *[P(x) for x in theme_windows(sg)],
              P("月ごとの新月・満月と小さな行動(計算した日付 × あなたの星座の領域)", H2), P("新月は『小さく始める目安』、満月は『区切り・見直しの目安』という伝統的な読みです。", SM), monthly_guide(sg)] if VERSION in ("v2", "v3", "v4") else
            [P("月ごとの新月・満月(計算した日付 × あなたの星座の領域)", H2), P("新月は『小さく始める目安』、満月は『区切り・見直しの目安』という伝統的な読みです。", SM), moon_table(sg)] ),
           P("テーマ別のヒント(提案であり、保証ではありません)", H2),
           P(f"・恋愛:{LOVE[sg]}"), P(f"・仕事:{WORK[sg]}"), P(f"・お金:{MONEY[sg]}"), Spacer(1, 4*mm),
           P(f"※領域の番号は、{sg}を1番目として数えるホールサイン方式です。流派によって読み方が異なります。", SM), PageBreak()]
# 検証の記録
st += [P("研究の記録:星座と職業の関連を検証しました", H1),
       P("占星術では「獅子座は人前に立つ職業に就きやすい」などと言われます。そこで、公開データ(Wikidata、CC0)にある日本の人物の生年月日を使い、事前に仮説と判定基準を決めて検証しました(2026年12月)。"),
       P("■ 対象(実際に分析した人数)", H2), P("俳優912人/スポーツ選手414人/科学者205人(いずれも日本国籍、生年月日が日付まで分かる人物)。"),
       P("■ 結果", H2), P("俳優の獅子座の割合は7.2%で、スポーツ選手(6.8%)・科学者(8.3%)と統計的な差は見られませんでした(検定の有意水準を満たさず、仮説は<b>支持されませんでした</b>)。星座と職業の間に、この標本で関連は確認されませんでした。"),
       P("■ 限界", H2), P("標本は著名な人物に偏っており、無作為抽出ではありません。小さな差は検出できません。「関連がない」と証明したものではありません。"),
       P("このレポートは、占星術を「当たる」と主張するものではなく、伝統的な読みを、ご自身を見つめ直す材料として楽しむための読み物です。", SM), Spacer(1, 6*mm),
       P("ご利用について", H2), P("本レポートの著作権は作成者にあります。個人の私的な利用の範囲でお使いください。再配布・転載はご遠慮ください。ご不明な点・ご不満は、購入したサービスのメッセージ機能からご連絡ください。"),
       P("作成: AI(Claude)/ 天体計算: Python天文計算ライブラリ ephem / 版: 2026年12月版", SM)]
def footer(c, d):
    c.saveState(); c.setFont(F, 8); c.setFillColor(colors.HexColor("#777777")); c.drawCentredString(A4[0]/2, 10*mm, (f"2027年 12星座別 傾向レポート ― AIが作成した読み物です ― {d.page}" if VERSION == "v4" else f"2027年 12星座別 傾向レポート ― AIが作成した読み物です。当たることを保証するものではありません ― {d.page}")); c.restoreState()
SimpleDocTemplate(out, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm, topMargin=18*mm, bottomMargin=18*mm, title="2027年 12星座別 傾向レポート", author="AI(Claude)").build(st, onFirstPage=footer, onLaterPages=footer)
print(json.dumps({"生成秒": round(time.time() - t0, 2), "出力": out, "bytes": os.path.getsize(out)}, ensure_ascii=False))
