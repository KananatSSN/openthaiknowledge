"""ข้อ 20 — 10 men and 2 women.

``check`` tries the numbers; n is the number of people."""
from fractions import Fraction

PARAMS = {'n': 100}
ANSWER = 12
VARIANTS = [{'n': 110}]


def solve(n=100):
    men = Fraction(38 + 8 + 4) * Fraction(6, 5)
    women = (n - men - 30 - 6) / 2
    return men - 50 + women


def check(n=100):
    return next(m + w for m in range(100) for w in range(100) if 6 * m == 38 + 8 + 4 + m and 50 + m + 30 + 6 + 2 * w == n)

