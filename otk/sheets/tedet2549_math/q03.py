"""ข้อ 3 — a is a common multiple of 3/4 and 5/6: 15/2.

``check`` tries a in steps of 1/24; m is the 24."""
from fractions import Fraction
from math import gcd, lcm

PARAMS = {'m': 24}
ANSWER = 180
VARIANTS = [{'m': 12}]


def solve(m=24):
    return m * Fraction(lcm(3, 5), gcd(4, 6))


def check(m=24):
    for k in range(1, 5000):
        a = Fraction(k, 24)
        if (a / Fraction(3, 4)).denominator == 1 and (a / Fraction(5, 6)).denominator == 1:
            return m * a
    return None

