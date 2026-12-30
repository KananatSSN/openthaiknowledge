"""ข้อ 16 — The product is 3/m, so the last denominator is 301.

``check`` multiplies step by step; b is the 100."""
from fractions import Fraction

PARAMS = {'b': 100}
ANSWER = 600
VARIANTS = [{'b': 50}]


def solve(b=100):
    m = 3 * b + 1
    m += m % 2 == 0
    return m + m - 2


def check(b=100):
    x, a = Fraction(1), 1
    while x >= Fraction(1, b):
        a += 2
        x *= Fraction(a, a + 2)
    return a + a + 2

