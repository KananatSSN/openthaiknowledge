"""ข้อ 11 — Eight sides of tiles.

``check`` tries the side; p is the length around."""
from fractions import Fraction

PARAMS = {'p': 96}
ANSWER = 12
VARIANTS = [{'p': 120}]


def solve(p=96):
    return Fraction(p, 4 * 2)


def check(p=96):
    return next(a for a in range(1, 99) if 2 * (2 * a + 2 * a) == p)

