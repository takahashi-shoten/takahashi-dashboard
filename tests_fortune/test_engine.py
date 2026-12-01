import datetime as dt, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from fortune_engine import *
J = dt.timezone(dt.timedelta(hours=9))
def D(*a): return dt.datetime(*a, tzinfo=J)

def test_sun_sign_boundaries():
    assert sun_sign(D(2000,3,25,12)) == "牡羊座"
    assert sun_sign(D(2000,3,19,12)) == "魚座"
    assert sun_sign(D(1990,7,1,12)) == "蟹座"
    assert sun_sign(D(1985,12,25,12)) == "山羊座"
def test_moon_known():  # 2000-01-21 皆既月食(満月) 月は獅子座付近、太陽は水瓶座
    assert moon_sign(D(2000,1,21,13,44)) == "獅子座"
def test_life_path():
    assert life_path(1990,5,17) == 5   # 1990→1, 5→5, 17→8 : 1+5+8=14→5(手計算)
def test_life_path_master():
    assert life_path(2000,1,1) == 4   # 2000→2, 1, 1 : 4(手計算)
    assert life_path(1975,11,11) == 8  # 回帰固定: 各成分を縮約(11,22,33は保持)後に合計 22+11+11=44→8。流派差あり
def test_kyusei():
    assert kyusei_honmei(D(1990,6,1)) == 1   # 1990年→ 1+9+9+0=19→10→1 → 11-1=10→1(一白)
    assert kyusei_honmei(D(2000,1,15)) == kyusei_honmei(D(1999,6,1))  # 立春前は前年
def test_pillars_known():
    p = four_pillars(D(2000,1,1,12))      # 2000-01-01は戊午日(広く知られた既知値)
    assert p["日柱"] == "戊午"
    assert p["年柱"] == "己卯"            # 立春前なので1999年=己卯
    p2 = four_pillars(D(1984,2,5,12)); assert p2["年柱"] == "甲子"  # 1984立春後
def test_risshun_date():
    from fortune_engine.engine import _risshun
    r = _risshun(2024); assert (r.month, r.day) == (2, 4)  # 2024立春 2/4 17:27 JST
    assert r.hour in (16,17,18)
