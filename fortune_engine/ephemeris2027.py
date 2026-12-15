"""2027年の天文イベントを ephem で算出(決定的)。時刻はJST。太陽・月・水星・木星・土星のみ。"""
import datetime as dt, math, ephem
from .engine import _ecl_lon, ZODIAC, JST

def _d(y, m, d, h=0): return dt.datetime(y, m, d, h, tzinfo=JST)
def lon(body, t): return _ecl_lon(body, t)
def sign_ingresses(bodyf, name, start, end, step_h=6):
    out, t, prev = [], start, None
    while t <= end:
        s = int(lon(bodyf(), t) // 30)
        if prev is not None and s != prev:
            lo, hi = t - dt.timedelta(hours=step_h), t
            for _ in range(30):
                mid = lo + (hi - lo) / 2
                if int(lon(bodyf(), mid) // 30) == prev: lo = mid
                else: hi = mid
            out.append({"天体": name, "日": hi.date().isoformat(), "から": ZODIAC[prev], "へ": ZODIAC[s]})
        prev = s; t += dt.timedelta(hours=step_h)
    return out
def mercury_retrogrades(year):
    """水星の逆行期間(黄経が減少に転じる日〜増加に戻る日)。1日刻みの差分で判定し、開始/終了日と星座を記録。"""
    t, end, res, cur = _d(year, 1, 1), _d(year + 1, 1, 1), [], None
    prev = lon(ephem.Mercury(), t - dt.timedelta(days=1))
    while t < end:
        now = lon(ephem.Mercury(), t); d = ((now - prev + 180) % 360) - 180
        if d < 0 and cur is None: cur = {"開始": t.date().isoformat(), "開始星座": ZODIAC[int(now // 30)]}
        if d >= 0 and cur is not None:
            cur["終了"] = t.date().isoformat(); cur["終了星座"] = ZODIAC[int(now // 30)]; res.append(cur); cur = None
        prev = now; t += dt.timedelta(days=1)
    if cur: cur["終了"] = "翌年"; res.append(cur)
    return res
def moons(year):
    """新月・満月(太陽と月の黄経差が0°/180°をまたぐ時刻)。"""
    res, t, end = [], _d(year, 1, 1), _d(year + 1, 1, 1)
    def el(tt): return (lon(ephem.Moon(), tt) - lon(ephem.Sun(), tt)) % 360
    prev = el(t)
    while t < end:
        t2 = t + dt.timedelta(hours=1); cur = el(t2)
        for target, kind in ((0, "新月"), (180, "満月")):
            a, b = (prev - target + 180) % 360 - 180, (cur - target + 180) % 360 - 180
            if a < 0 <= b and abs(b - a) < 90:
                res.append({"種類": kind, "日時JST": t2.strftime("%Y-%m-%d %H:%M"), "月の星座": ZODIAC[int(lon(ephem.Moon(), t2) // 30)]})
        prev = cur; t = t2
    return res
def year_events(year=2027):
    s, e = _d(year, 1, 1), _d(year + 1, 1, 1)
    return {"木星の星座移動": sign_ingresses(ephem.Jupiter, "木星", s, e), "土星の星座移動": sign_ingresses(ephem.Saturn, "土星", s, e),
            "木星の期首星座": ZODIAC[int(lon(ephem.Jupiter(), s) // 30)], "土星の期首星座": ZODIAC[int(lon(ephem.Saturn(), s) // 30)],
            "水星逆行": mercury_retrogrades(year), "新月満月": moons(year)}
if __name__ == "__main__":
    import json, sys; print(json.dumps(year_events(2027), ensure_ascii=False, indent=1))
