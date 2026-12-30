"""ข้อ 6 — 4,000 ÷ 8.

``check`` fills the bottle; n is the number of cups."""
from fractions import Fraction

PARAMS = {'n': 8}
ANSWER = 500
VARIANTS = [{'n': 5}]


def solve(n=8):
    return Fraction(4000, n)


def check(n=8):
    return next(x for x in range(1, 4001) if sum([x] * n) == 4000)

