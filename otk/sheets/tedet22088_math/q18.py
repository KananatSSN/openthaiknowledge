"""ข้อ 18 — A/B = (1/15) ÷ (3/10) = 2/9.

``check`` gives the common part an area; k is the 15."""
from fractions import Fraction
from math import gcd

PARAMS = {'k': 15}
ANSWER = 29
VARIANTS = [{'k': 20}]


def solve(k=15):
    x = Fraction(1, k) / Fraction(3, 10)
    return 10 * x.numerator + x.denominator


def check(k=15):
    common = 3
    a, b = 10, common * k
    while gcd(a, b) > 1:
        g = gcd(a, b)
        a, b = a // g, b // g
    return 10 * a + b

