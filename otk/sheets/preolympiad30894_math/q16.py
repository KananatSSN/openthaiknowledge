"""ข้อ 16 — (x + 2)(ax + 2)/4 has x² term a/4 = 6, so a = 24, b = (2a + 2)/4 = 12.5 and a − 2b = −1.

6 is ``k``. ``check`` compares values at x = 1 and x = −1."""
from fractions import Fraction

PARAMS = {'k': 6}
ANSWER = -1
VARIANTS = [{'k': 1}, {'k': 3}, {'k': -2}]


def solve(k=6):
    a = 4 * k
    return a - 2 * Fraction(2 * a + 2, 4)


def check(k=6):
    # x = −1: (−1)(2 − a)/(−4) = k − b + 1;  x = 1: 3(a + 2)/4 = k + b + 1
    # adding them removes b: (2 − a)/4 + 3(a + 2)/4 = 2k + 2
    a = Fraction(4 * (2 * k + 2) - 8, 2)
    b = Fraction(3 * (a + 2), 4) - k - 1
    assert Fraction((1 - 2) * (2 - a), -4) == k - b + 1
    return a - 2 * b
