"""ข้อ 25 — f(25/64) = 25/32 and f(20/21) = 2/21: the difference 461/672 gives 1133.

``check`` clears denominators with whole numbers; n is the 25."""
from fractions import Fraction
from math import gcd

PARAMS = {'n': 25}
ANSWER = 1133
VARIANTS = [{'n': 41}]


def solve(n=25):
    v = 1 - abs(1 - 2 * Fraction(n, 64)) - Fraction(2, 21)
    return v.numerator + v.denominator


def check(n=25):
    top = (2 * n if 2 * n <= 64 else 2 * (64 - n)) * 21 - 2 * 64
    g = gcd(top, 64 * 21)
    return top // g + 64 * 21 // g
