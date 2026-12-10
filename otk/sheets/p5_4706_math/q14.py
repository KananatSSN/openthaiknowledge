"""ข้อ 14 — 2.3 m − 0.95 m = 1.35 m = 135 cm (option 2).

The answer is the difference in centimetres. ``check`` converts each height to centimetres first."""

from fractions import Fraction

PARAMS = {'cab': 2.3, 'desk': 0.95}
ANSWER = 135
VARIANTS = [{'desk': 0.75}, {'cab': 1.85}, {'cab': 2.05, 'desk': 0.68}]


def solve(cab=2.3, desk=0.95):
    v = (Fraction(str(cab)) - Fraction(str(desk))) * 100
    return int(v) if v.denominator == 1 else float(v)


def check(cab=2.3, desk=0.95):
    return round(cab * 100) - round(desk * 100)
