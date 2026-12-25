"""ข้อ 39 — y = 10 + mx: 60 + 18m = 51 gives m = −½ (so y stays positive). From 0 to 3: 30 − 2.25 = 27.75.

``area`` is the 51. ``check`` finds the slope by bisection."""
from fractions import Fraction

PARAMS = {'area': 51}
ANSWER = Fraction(111, 4)
VARIANTS = [{'area': 48}, {'area': 57}, {'area': 45}]


def solve(area):
    m = Fraction(area - 60, 18)
    return 30 + Fraction(9, 2) * m


def check(area):
    part = lambda m, w: w * (10 + 10 + m * w) / 2        # a trapezium
    lo, hi = -1.0, 0.0
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if part(m, 6) < area else (lo, m)
    return part(lo, 3)
