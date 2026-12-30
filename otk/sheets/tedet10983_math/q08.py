"""ข้อ 8 — 10 89/100.

``check`` divides with remainder; t is the numerator of the tenths."""
from fractions import Fraction
from math import gcd

PARAMS = {'t': 3}
ANSWER = 199
VARIANTS = [{'t': 7}]


def solve(t=3):
    x = Fraction(30 + t, 10) ** 2
    whole = x.numerator // x.denominator
    rest = x - whole
    return whole + rest.numerator + rest.denominator


def check(t=3):
    a, b = divmod((30 + t) ** 2, 100)
    k = gcd(b, 100)
    return a + b // k + 100 // k

