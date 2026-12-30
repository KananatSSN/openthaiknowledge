"""ข้อ 15 — 160/9 and 300/9 have the common step 20/9: 8 + 15 gaps.

``check`` tries every number of gaps; b is the 300 ninths."""
from fractions import Fraction
from math import gcd

PARAMS = {'b': 300}
ANSWER = 24
VARIANTS = [{'b': 280}]


def solve(b=300):
    return (160 + b) // gcd(160, b) + 1


def check(b=300):
    for gaps in range(1, 1000):
        step = Fraction(160 + b, 9 * gaps)
        if (Fraction(160, 9) / step).denominator == 1:
            return gaps + 1
    return None

