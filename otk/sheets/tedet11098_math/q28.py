"""ข้อ 28 — With x right on both, 3.2x + 1.6x − x = 76.

``check`` counts students one by one; n is the 24 percent with both wrong."""
from fractions import Fraction

PARAMS = {'n': 24}
ANSWER = 68
VARIANTS = [{'n': 43}]


def solve(n=24):
    x = (100 - n) / (Fraction(10000, 3125) + Fraction(1000, 625) - 1)
    return 100 - x * Fraction(1000, 625)


def check(n=24):
    for both in range(1, 100):
        first, second = Fraction(both * 10000, 3125), Fraction(both * 1000, 625)
        if first + second - both == 100 - n:
            return 100 - second
    return None

