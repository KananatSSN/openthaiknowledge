"""ข้อ 2 — The boxes are the denominators.

``check`` tries the divisors; f lists numerator and denominator."""
from fractions import Fraction

PARAMS = {'f': ((5, 8), (6, 7), (9, 10), (7, 13))}
ANSWER = 13
VARIANTS = [{'f': ((5, 8), (6, 7), (9, 10), (7, 9))}]


def solve(f=((5, 8), (6, 7), (9, 10), (7, 13))):
    return max(d for _, d in f)


def check(f=((5, 8), (6, 7), (9, 10), (7, 13))):
    return max(next(x for x in range(1, 99) if Fraction(n, x) == Fraction(n, d)) for n, d in f)

