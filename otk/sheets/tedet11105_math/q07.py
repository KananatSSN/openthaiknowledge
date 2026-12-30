"""ข้อ 7 — 19/36.

``check`` works in 36ths; n is the numerator for the lime water in quarters."""
from fractions import Fraction
from math import gcd

PARAMS = {'n': 1}
ANSWER = 684
VARIANTS = [{'n': 3}]


def solve(n=1):
    x = Fraction(n, 4) + Fraction(5, 18)
    return x.numerator * x.denominator


def check(n=1):
    top = 9 * n + 10
    k = gcd(top, 36)
    return (top // k) * (36 // k)

