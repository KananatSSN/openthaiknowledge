"""ข้อ 15 — townhouses 90° = 200 rai, houses 300, park 18° = 40, stadium 2.5% = 20: offices 800 − 560 = 240 rai.

The answer is the office area. ``check`` works in degrees."""

from fractions import Fraction

PARAMS = {'total': 800, 'town_deg': 90, 'ratio': (2, 3), 'stadium': (5, 2), 'park_deg': 18}
ANSWER = 240
VARIANTS = [{'total': 1200}, {'ratio': (1, 2)}, {'park_deg': 36}]


def solve(total=800, town_deg=90, ratio=(2, 3), stadium=(5, 2), park_deg=18):
    town = Fraction(total * town_deg, 360)
    house = town / Fraction(*ratio)
    stadium = total * Fraction(*stadium) / 100
    park = Fraction(total * park_deg, 360)
    v = total - town - house - stadium - park
    return int(v) if v.denominator == 1 else float(v)


def check(total=800, town_deg=90, ratio=(2, 3), stadium=(5, 2), park_deg=18):
    town_d = Fraction(town_deg)
    house_d = town_d * ratio[1] / ratio[0]
    stad_d = Fraction(360 * stadium[0], 100 * stadium[1])
    off_d = 360 - town_d - house_d - stad_d - park_deg
    v = total * off_d / 360
    return int(v) if v.denominator == 1 else float(v)
