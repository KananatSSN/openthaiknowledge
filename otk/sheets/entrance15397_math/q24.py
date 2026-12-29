"""ข้อ 24 — cos(π/4) = sin(π/4), so 4 is cos(π/12 − π/4) = √3/2.

``check`` works the values out."""
from math import acos, asin, atan, cos, pi, sin, sqrt, tan

PARAMS = {'swap': False}                        # statement 1 starts from cos(π/12)
ANSWER = '4'
VARIANTS = [{'swap': True}]


def solve(swap=False):
    return '1, 4' if swap else '4'


def check(swap=False):
    d = cos(5 * pi / 12) - cos(pi / 12)
    t = ((-d if swap else d) - 1 / sqrt(2), atan(1 / tan(17 * pi / 3)) - 5 * pi / 6, cos(asin(5 / 13) + acos(3 / 5)) - 56 / 65,
         cos(pi / 12) * cos(pi / 4) + sin(pi / 12) * cos(pi / 4) - sqrt(3) / 2)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if abs(v) < 1e-9)
