"""ข้อ 6 — 25 boxes on every half metre.

``check`` divides the volumes; n is the number of boxes."""
from fractions import Fraction

PARAMS = {'n': 200}
ANSWER = 4
VARIANTS = [{'n': 250}]


def solve(n=200):
    return Fraction(n, 5 * 5) / 2


def check(n=200):
    return next(m for m in range(1, 100) if 250 * 250 * 100 * m == n * 50 ** 3)

