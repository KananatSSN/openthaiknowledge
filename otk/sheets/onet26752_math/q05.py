"""ข้อ 5 — About 0.669 + 1.335 + 0.503 = 2.507, which is closest to 3.

``check`` compares exact distances; a is the 2009."""
from fractions import Fraction

PARAMS = {'a': 2009}
ANSWER = 3
VARIANTS = [{'a': 1009}]


def solve(a=2009):
    return round(2007 / 2999 + 8008 / 5998 + a / 3997)


def check(a=2009):
    v = Fraction(2007, 2999) + Fraction(8008, 5998) + Fraction(a, 3997)
    return min((1, 2, 3, 4), key=lambda k: abs(v - k))

