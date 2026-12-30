"""ข้อ 11 — 0.2424… = 24/99 = 8/33.

``check`` adds many terms and finds the fraction; p is the 2 of the first sum."""
from fractions import Fraction

PARAMS = {'p': 2}
ANSWER = 41
VARIANTS = [{'p': 5}]


def solve(p=2):
    x = Fraction(10 * p + 4, 99)
    return x.numerator + x.denominator


def check(p=2):
    x = sum(Fraction(p, 10 ** (2 * k + 1)) + Fraction(4, 10 ** (2 * k + 2)) for k in range(12))
    for b in range(1, 200):
        a = round(x * b)
        if abs(Fraction(a, b) - x) < Fraction(1, 10 ** 20):
            return a + b
    return None

