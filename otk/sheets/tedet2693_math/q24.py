"""ข้อ 24 — The whole numbers give 10 and the twentieths 10/20.

``check`` adds all terms; n is the 20."""
from fractions import Fraction
from math import gcd

PARAMS = {'n': 20}
ANSWER = 13
VARIANTS = [{'n': 10}]


def solve(n=20):
    x = sum((-1) ** (k + 1) * (n - k + Fraction(k, n)) for k in range(1, n))
    whole = x.numerator // x.denominator
    return whole + (x - whole).numerator + x.denominator


def check(n=20):
    whole = part = 0
    for a in range(n - 1, 0, -2):
        whole += a
        part += n - a
    for a in range(n - 2, 0, -2):
        whole -= a
        part -= n - a
    whole, part = whole + part // n, part % n
    g = gcd(part, n)
    return whole + part // g + n // g

