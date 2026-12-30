"""ข้อ 79 — Foci (±4, 6), focal sum 37/5 + 13/5 = 10: a = 5, b = 3, so the minor axis is 6 long and option 3 is wrong.

``check`` measures the curves; m is the length stated in option 3."""
from fractions import Fraction
from math import dist, sqrt

PARAMS = {'m': 3}
ANSWER = '3'
VARIANTS = [{'m': 6}]


def solve(m=3):
    return 'ไม่มี' if m == 2 * 3 else '3'


def check(m=3):
    def h(x, y):
        return 3 * x * x - y * y + 12 * y - 48
    right = next(x for x in range(1, 20) if h(x, 6) == 0)
    # foci: equal difference 2·right for points of the curve
    pts = [(sqrt((y * y - 12 * y + 48) / 3), y) for y in (0, 3, 9, 14)]
    c = next(c for c in range(right + 1, 20) if all(abs(dist(p, (-c, 6)) - dist(p, (c, 6)) - 2 * right) < 1e-9 for p in pts))
    P = (3, float(Fraction(18, 5)))
    major = dist(P, (c, 6)) + dist(P, (-c, 6))
    minor = 2 * sqrt((major / 2) ** 2 - c * c)
    good = (h(-2, 6) == 0, abs(major / 2 + right - 7) < 1e-9, abs(minor - m) < 1e-9, abs(major - minor - 4) < 1e-9)
    return ', '.join(k for k, ok in zip('1234', good) if not ok) or 'ไม่มี'
