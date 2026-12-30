"""ข้อ 22 — 10/21 = 6.67/14, so 1 to 6.

``check`` compares by multiplying; n is the numerator of Cara."""
from fractions import Fraction

PARAMS = {'n': 10}
ANSWER = 21
VARIANTS = [{'n': 8}]


def solve(n=10):
    return sum(x for x in range(1, 99) if Fraction(x, 14) < Fraction(n, 21))


def check(n=10):
    last = max(x for x in range(1, 99) if 3 * x < 2 * n)
    return last * (last + 1) // 2

