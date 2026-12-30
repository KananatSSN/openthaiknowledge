"""ข้อ 7 — 64 less the multiples of 5 and 13.

``check`` tests every fraction; d is the denominator."""
from math import gcd
from fractions import Fraction

PARAMS = {'d': 65}
ANSWER = 48
VARIANTS = [{'d': 60}]


def solve(d=65):
    return sum(gcd(k, d) == 1 for k in range(1, d))


def check(d=65):
    return len({Fraction(k, d) for k in range(1, d)} - {Fraction(a, b) for b in range(1, d) for a in range(1, b)})

