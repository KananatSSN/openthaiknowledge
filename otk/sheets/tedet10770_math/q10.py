"""ข้อ 10 — 20 ml for a box.

``check`` tries the number of boxes; w is the amount of water."""
from fractions import Fraction

PARAMS = {'w': 160}
ANSWER = 120
VARIANTS = [{'w': 200}]


def solve(w=160):
    return 500 - w - w * Fraction(7 + 4, 8)


def check(w=160):
    return next(x for x in range(500) if 8 * (500 - x) == w * (8 + 7 + 4))

