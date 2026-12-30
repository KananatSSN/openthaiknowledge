"""ข้อ 5 — x = 5/2 gives k = 5/4, x = −3 gives a negative k.

``check`` puts in the roots; m is the 3 of −3x."""
from fractions import Fraction
from math import gcd

PARAMS = {'m': 3}
ANSWER = 9
VARIANTS = [{'m': 4}]


def solve(m=3):
    k = m * Fraction(5, 2) - Fraction(25, 4)
    return k.numerator + k.denominator


def check(m=3):
    roots = [Fraction(p, d) for d in (1, 2) for p in range(-15, 16) if 2 * p * p + p * d == 15 * d * d and gcd(p, d) == 1]
    good = {m * x - x * x for x in roots if m * x - x * x > 0}
    k = good.pop()
    return k.numerator + k.denominator if not good else None

