"""ข้อ 8 — 40 + 60 = 100.

``check`` uses the shoelace formula; b is the 11 m."""
from fractions import Fraction
from math import isqrt

PARAMS = {'b': 11}
ANSWER = 10
VARIANTS = [{'b': 22}]


def solve(b=11):
    area = Fraction(10 * 8, 2) + Fraction(b + 4, 2) * 8
    return isqrt(int(area))


def check(b=11):
    def area(pts):
        return abs(Fraction(sum(a * y - x * b for (a, b), (x, y) in zip(pts, pts[1:] + pts[:1])), 2))
    total = area([(0, 0), (10, 0), (0, 8)]) + area([(0, 0), (8, 0), (8, 4), (0, b)])
    return next((s for s in range(1, 100) if s * s == total), None)

