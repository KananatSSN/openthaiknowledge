"""ข้อ 11 — 0.9 price = 1.2 cost, so (n − 10) · 4/3 = 1.25n and n = 160.

``check`` tries the numbers; g is the 25."""
from fractions import Fraction

PARAMS = {'g': 25}
ANSWER = 160
VARIANTS = [{'g': 28}]


def solve(g=25):
    return round(Fraction(40, 3) / (Fraction(4, 3) - Fraction(100 + g, 100)))


def check(g=25):
    # in units of the cost of one telephone, times 300
    return next(n for n in range(20, 5000, 10) if (n - 10) * 400 == 3 * (100 + g) * n)

