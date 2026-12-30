"""ข้อ 13 — 0.12 of the rod is 15 cm, so it is 125 cm long.

``check`` tries the lengths; d is the difference."""
from fractions import Fraction

PARAMS = {'d': 15}
ANSWER = 90
VARIANTS = [{'d': 30}]


def solve(d=15):
    rod = d * 100 // (84 - 72)
    return rod * 18 // 25


def check(d=15):
    rod = next(r for r in range(1, 1000) if Fraction(84, 100) * r - Fraction(18, 25) * r == d)
    return next(x for x in range(rod) if 25 * x == 18 * rod)

