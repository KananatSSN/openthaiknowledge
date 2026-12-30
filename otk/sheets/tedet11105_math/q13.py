"""ข้อ 13 — 5,550 baht less than from adults only.

``check`` tries the number; m is the money."""
from fractions import Fraction

PARAMS = {'m': 21450}
ANSWER = 370
VARIANTS = [{'m': 21600}]


def solve(m=21450):
    return Fraction(900 * 30 - m, 15)


def check(m=21450):
    return next(c for c in range(901) if 15 * c + 30 * (900 - c) == m)

