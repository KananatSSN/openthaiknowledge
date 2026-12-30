"""ข้อ 13 — 3/50.

``check`` works in fiftieths; c is the numerator for cotton."""
from fractions import Fraction
from math import gcd

PARAMS = {'c': 17}
ANSWER = 53
VARIANTS = [{'c': 18}]


def solve(c=17):
    x = 1 - Fraction(c, 25) - Fraction(13, 50)
    return x.numerator + x.denominator


def check(c=17):
    left = 50 - 2 * c - 13
    k = gcd(left, 50)
    return left // k + 50 // k

