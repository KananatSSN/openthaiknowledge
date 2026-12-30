"""ข้อ 27 — 18,000,000 g over 50,000 worms.

``check`` shares out kilograms; w is the number of worms."""
from fractions import Fraction

PARAMS = {'w': 50000}
ANSWER = 360
VARIANTS = [{'w': 40000}]


def solve(w=50000):
    return Fraction(18 * 10 ** 6, w)


def check(w=50000):
    return next(g for g in range(1, 1000) if g * w == 18 * 1000 * 1000)

