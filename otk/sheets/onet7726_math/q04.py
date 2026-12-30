"""ข้อ 4 — 0 = −a · k²/9 + k² gives a = 9.

``check`` tries a for several k; n is the 3 in k/3."""
from fractions import Fraction

PARAMS = {'n': 3}
ANSWER = 9
VARIANTS = [{'n': 2}]


def solve(n=3):
    return n * n


def check(n=3):
    return next(a for a in range(1, 100) if all(-a * Fraction(k, n) ** 2 + k * k == 0 for k in (1, 2, 5)))

