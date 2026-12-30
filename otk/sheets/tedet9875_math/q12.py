"""ข้อ 12 — 12 boxes with 11 and 7 notes each.

``check`` tries the number of boxes with equal shares of both notes; b is the number of 20-baht notes."""
from math import gcd
from fractions import Fraction

PARAMS = {'b': 84}
ANSWER = 690
VARIANTS = [{'b': 72}]


def solve(b=84):
    g = gcd(132, b)
    return 132 // g * 50 + b // g * 20


def check(b=84):
    n = max(n for n in range(1, min(132, b) + 1) if 132 % n == 0 and b % n == 0)
    return Fraction(132 * 50 + b * 20, n)

