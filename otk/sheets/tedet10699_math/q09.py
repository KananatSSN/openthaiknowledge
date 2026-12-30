"""ข้อ 9 — 242 + 121.

``check`` uses the shoelace formula; h is the height 11 of the triangle."""
from fractions import Fraction

PARAMS = {'h': 11}
ANSWER = 363
VARIANTS = [{'h': 12}]


def solve(h=11):
    return 22 * 11 + Fraction(22 * h, 2)


def check(h=11):
    pts = [(0, 0), (11, -h), (22, 0), (22, 11), (0, 11)]
    return Fraction(sum(a * y - x * b for (a, b), (x, y) in zip(pts, pts[1:] + pts[:1])), 2)

