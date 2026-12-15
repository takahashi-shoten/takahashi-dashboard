"""個別レポート用のプロフィール計算(入力: 生年月日。出生時刻は任意)。入力は保存・出力ログに残さない設計(呼び出し側で扱う)。"""
import datetime as dt, ephem
from .engine import _ecl_lon, ZODIAC, JST, life_path
PLANETS = {"太陽": ephem.Sun, "月": ephem.Moon, "水星": ephem.Mercury, "金星": ephem.Venus, "火星": ephem.Mars}
def profile(y, m, d, hh=None, mm=None):
    """hh=None(時刻不明)は正午JSTで計算し、月が当日中に星座を替える場合は moon_uncertain=True。"""
    t = dt.datetime(y, m, d, 12 if hh is None else hh, 0 if mm is None else mm, tzinfo=JST)
    out = {"date": f"{y}-{m:02d}-{d:02d}", "time_known": hh is not None, "lp": life_path(y, m, d)}
    for k, B in PLANETS.items():
        out[k] = ZODIAC[int(_ecl_lon(B(), t) // 30)]
    if hh is None:
        a = ZODIAC[int(_ecl_lon(ephem.Moon(), dt.datetime(y, m, d, 0, 0, tzinfo=JST)) // 30)]
        b = ZODIAC[int(_ecl_lon(ephem.Moon(), dt.datetime(y, m, d, 23, 59, tzinfo=JST)) // 30)]
        out["moon_uncertain"] = a != b; out["moon_candidates"] = [a, b] if a != b else [a]
    else: out["moon_uncertain"] = False
    return out
def birthday_2027_moon(m, d):
    """2027年の誕生日の月の星座と位相(新月からの経過 0-360度)。"""
    t = dt.datetime(2027, m, d, 12, tzinfo=JST)
    el = (_ecl_lon(ephem.Moon(), t) - _ecl_lon(ephem.Sun(), t)) % 360
    ph = "新月に近い" if el < 45 or el >= 315 else "上弦に向かう" if el < 135 else "満月に近い" if el < 225 else "下弦に向かう"
    return {"月の星座": ZODIAC[int(_ecl_lon(ephem.Moon(), t) // 30)], "位相": ph}

def facts_for(prof, interest, year_ev=None):
    """LLMに渡す『計算済みの事実』。月星座は、出生時刻不明で当日中に変わる場合は確定させず候補を示す。"""
    from .ephemeris2027 import year_events
    ev = year_ev or year_events(2027); sun = prof["太陽"]; Z = ZODIAC
    def house(sign): return (Z.index(sign) - Z.index(sun)) % 12 + 1
    jA, jB, sat = ev["木星の期首星座"], ev["木星の星座移動"][0]["へ"], ev["土星の期首星座"]
    f = {"関心": interest, "太陽星座": sun, "月星座": prof["月"], "水星": prof["水星"], "金星": prof["金星"], "火星": prof["火星"], "数秘ライフパス": prof["lp"],
         "2027年_木星_前半の領域番号": house(jA), "2027年_木星_後半の領域番号": house(jB), "木星の移動日": ev["木星の星座移動"][0]["日"][5:].replace("-", "/"),
         "2027年_土星の領域番号": house(sat), "領域の数え方": "太陽星座を1番目とするホールサイン"}
    if prof.get("moon_uncertain"):
        f["月星座"] = "出生時刻不明のため確定しない(" + "または".join(prof["moon_candidates"]) + "のどちら)"; f["月星座候補"] = prof["moon_candidates"]
    return f
