"""ข้อ 8 — 220/360 = 11/18.

``check`` counts and reduces by hand; g is the number of pupils with group O."""
from fractions import Fraction

PARAMS = {'g': 112}
ANSWER = 29
VARIANTS = [{'g': 52}]


def solve(g=112):
    p = Fraction(108 + g, 108 + 64 + g + 76)
    return p.numerator + p.denominator


def check(g=112):
    b, a = 108 + g, 248 + g
    for k in range(a, 1, -1):
        if a % k == 0 and b % k == 0:
            a, b = a // k, b // k
    return a + b

