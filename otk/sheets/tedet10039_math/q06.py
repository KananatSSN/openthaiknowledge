"""ข้อ 6 — Three radii make the side of 24 cm.

``check`` tries the radius; p is the perimeter."""
from fractions import Fraction

PARAMS = {'p': 96}
ANSWER = 16
VARIANTS = [{'p': 120}]


def solve(p=96):
    return Fraction(p, 4) / 3 * 2


def check(p=96):
    return next(2 * r for r in range(1, 100) if 4 * (r + 2 * r) == p)

