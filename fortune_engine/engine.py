from __future__ import annotations
import datetime as dt, math
import ephem

ZODIAC = ["牡羊座","牡牛座","双子座","蟹座","獅子座","乙女座","天秤座","蠍座","射手座","山羊座","水瓶座","魚座"]
STEMS = ["甲","乙","丙","丁","戊","己","庚","辛","壬","癸"]
BRANCHES = ["子","丑","寅","卯","辰","巳","午","未","申","酉","戌","亥"]
JST = dt.timezone(dt.timedelta(hours=9))

def _utc(d: dt.datetime) -> dt.datetime:
    if d.tzinfo is None: d = d.replace(tzinfo=JST)
    return d.astimezone(dt.timezone.utc)

def _ecl_lon(body, d: dt.datetime) -> float:
    """地心の黄経(度, 日付時点の分点)。ephemのecliptic変換を使用。"""
    u = _utc(d); body.compute(u.strftime("%Y/%m/%d %H:%M:%S"), epoch=u.strftime("%Y/%m/%d %H:%M:%S"))
    return math.degrees(ephem.Ecliptic(body).lon) % 360

def sun_sign(d: dt.datetime) -> str:
    return ZODIAC[int(_ecl_lon(ephem.Sun(), d) // 30)]

def moon_sign(d: dt.datetime) -> str:
    return ZODIAC[int(_ecl_lon(ephem.Moon(), d) // 30)]

def planet_longitudes(d: dt.datetime) -> dict:
    bodies = dict(太陽=ephem.Sun(), 月=ephem.Moon(), 水星=ephem.Mercury(), 金星=ephem.Venus(), 火星=ephem.Mars(),
                  木星=ephem.Jupiter(), 土星=ephem.Saturn())
    out = {}
    for k, b in bodies.items():
        lon = _ecl_lon(b, d); out[k] = {"lon": round(lon, 3), "sign": ZODIAC[int(lon // 30)]}
    return out

def life_path(y: int, m: int, dd: int) -> int:
    """数秘術のライフパス数(11,22,33はマスターナンバーとして保持)。"""
    def red(n):
        while n > 9 and n not in (11, 22, 33): n = sum(map(int, str(n)))
        return n
    return red(red(y) + red(m) + red(dd))

def solar_term_longitude_time(year: int, lon_deg: float, near: dt.datetime) -> dt.datetime:
    """太陽黄経がlon_degになる時刻(JST)を二分法で求める(nearの前後約20日で探索)。"""
    def f(t): return ((_ecl_lon(ephem.Sun(), t) - lon_deg + 180) % 360) - 180
    lo, hi = near - dt.timedelta(days=20), near + dt.timedelta(days=20)
    flo = f(lo)
    for _ in range(50):
        mid = lo + (hi - lo) / 2
        if (f(mid) > 0) == (flo > 0): lo = mid
        else: hi = mid
    return (lo + (hi - lo) / 2).astimezone(JST)

def _risshun(year: int) -> dt.datetime:  # 立春(黄経315度)
    return solar_term_longitude_time(year, 315, dt.datetime(year, 2, 4, 12, tzinfo=JST))

def kyusei_honmei(birth: dt.datetime) -> int:
    """九星気学の本命星(1=一白水星...9=九紫火星)。立春前は前年扱い。"""
    y = birth.year if birth.astimezone(JST) >= _risshun(birth.year) else birth.year - 1
    s = sum(map(int, str(y))); 
    while s > 9: s = sum(map(int, str(s)))
    n = 11 - s
    while n > 9: n -= 9
    return n

def _jdn(y, m, d):
    a = (14 - m) // 12; yy = y + 4800 - a; mm = m + 12 * a - 3
    return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - yy // 100 + yy // 400 - 32045

def four_pillars(birth: dt.datetime) -> dict:
    """四柱推命の年・月・日柱(時柱は出生時刻が必要なため、hour柱は時刻ありの場合のみ)。節入りは天文計算。"""
    b = birth.astimezone(JST) if birth.tzinfo else birth.replace(tzinfo=JST)
    y = b.year if b >= _risshun(b.year) else b.year - 1
    ys = (y - 4) % 10; yb = (y - 4) % 12
    # 月: 太陽黄経315度(立春)を寅月の始まりとし、30度ごとに進む
    lon = _ecl_lon(ephem.Sun(), b)
    m_idx = int(((lon - 315) % 360) // 30)  # 0=寅月
    mb = (2 + m_idx) % 12
    ms = ((ys % 5) * 2 + 2 + m_idx) % 10   # 五虎遁: 甲己の年は丙寅から
    # 日柱: 23時以降は翌日扱いにしない(流派差。ここでは暦日で固定し、注記する)
    jdn = _jdn(b.year, b.month, b.day)
    ds = (jdn + 9) % 10; db = (jdn + 1) % 12
    P = lambda s, br: STEMS[s] + BRANCHES[br]
    out = {"年柱": P(ys, yb), "月柱": P(ms, mb), "日柱": P(ds, db)}
    if b.hour or b.minute:
        hb = ((b.hour + 1) // 2) % 12; hs = ((ds % 5) * 2 + hb) % 10
        out["時柱"] = P(hs, hb)
    out["注記"] = "日柱は暦日で計算(23時台の扱いは流派差)。時柱は出生時刻がある場合のみ。"
    return out

def compatibility_numerology(a: tuple, b: tuple) -> dict:
    """ライフパス数の組合せ(数秘術の伝統的な読み。統計的に検証された相性ではない)。"""
    la, lb = life_path(*a), life_path(*b)
    return {"a": la, "b": lb, "同じ数": la == lb, "差": abs(la - lb), "区分": "伝統的な読みの入力値であり、的中を主張しない"}
