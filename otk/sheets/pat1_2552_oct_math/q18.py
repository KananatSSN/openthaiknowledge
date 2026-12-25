"""ข้อ 18 — every pair with the sum 7 has a die with at least 4: 6/36 = 1/6.

``total`` and ``least`` are the 7 and 4. ``check`` lists the 36 throws."""
from fractions import Fraction

PARAMS = {'total': 7, 'least': 4}
ANSWER = Fraction(1, 6)
VARIANTS = [{'total': 6}, {'total': 5}, {'least': 6}]


def solve(total, least):
    pairs = lambda top: max(0, min(top, total - 1) - max(1, total - top) + 1)
    return Fraction(pairs(6) - pairs(least - 1), 36)


def check(total, least):
    throws = [(a, b) for a in range(1, 7) for b in range(1, 7)]
    return Fraction(sum(a + b == total and (a >= least or b >= least) for a, b in throws), 36)
