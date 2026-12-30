"""ข้อ 13 — 36 g of protein.

``check`` tries the weight; e is the weight of the eggs."""
from fractions import Fraction

PARAMS = {'e': 60}
ANSWER = 300
VARIANTS = [{'e': 50}]


def solve(e=60):
    return Fraction(60 * e, 12)


def check(e=60):
    return next(w for w in range(1, 2000) if 12 * w == 60 * e)

