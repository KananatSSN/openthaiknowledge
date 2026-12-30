"""ข้อ 23 — 11/16 − 6/16.

``check`` tries sixteenths; t is the weight on the left in eighths."""
from fractions import Fraction
from math import gcd

PARAMS = {'t': 11}
ANSWER = 21
VARIANTS = [{'t': 13}]


def solve(t=11):
    x = Fraction(t, 8) / 2 - Fraction(3, 8)
    return x.numerator + x.denominator


def check(t=11):
    for n in range(1, 99):
        # star n/16, triangle as heavy as star and ball
        if 2 * (n + 6) == 2 * t:
            k = gcd(n, 16)
            return n // k + 16 // k

