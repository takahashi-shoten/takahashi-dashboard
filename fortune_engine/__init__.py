"""占術の計算エンジン(決定的。AIは文章化にだけ使い、結果の根拠は必ずここの計算から得る)。
依存: ephem(MIT系, 天文計算)。Swiss Ephemeris(AGPL/商用有償)は不採用(ライセンス未解決のため)。
伝統的な解釈と統計的事実は別物。ここは『計算』のみで、当たるかどうかは主張しない。"""
from .engine import (sun_sign, moon_sign, planet_longitudes, life_path, kyusei_honmei,
                     four_pillars, compatibility_numerology, ZODIAC, solar_term_longitude_time)
