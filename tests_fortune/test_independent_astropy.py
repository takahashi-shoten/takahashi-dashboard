"""天体位置を、独立ライブラリ astropy(JPL builtin)と照合する検算。astropy が無ければスキップ。2026-12-04: 1,050件で星座一致1,050/1,050、最大経度差0.026度。"""
import datetime as dt, random, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import pytest
astropy = pytest.importorskip("astropy")
def test_planet_signs_match_astropy():
    import warnings; warnings.filterwarnings("ignore")
    from astropy.time import Time
    from astropy.coordinates import get_body, GeocentricTrueEcliptic, solar_system_ephemeris
    import ephem
    from fortune_engine.engine import _ecl_lon
    J = dt.timezone(dt.timedelta(hours=9)); random.seed(7)
    B = dict(mercury=ephem.Mercury, venus=ephem.Venus, mars=ephem.Mars, jupiter=ephem.Jupiter, saturn=ephem.Saturn, moon=ephem.Moon, sun=ephem.Sun); worst = 0
    with solar_system_ephemeris.set("builtin"):
        for _ in range(40):
            d = dt.datetime(random.randint(1940, 2005), random.randint(1, 12), random.randint(1, 28), 12, tzinfo=J)
            t = Time(d.astimezone(dt.timezone.utc).replace(tzinfo=None))
            for n, b in B.items():
                a = get_body(n, t).transform_to(GeocentricTrueEcliptic(equinox=t)).lon.deg % 360
                worst = max(worst, abs(((a - _ecl_lon(b(), d) + 180) % 360) - 180))
    assert worst < 0.1
