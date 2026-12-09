"""ข้อ 2 — 1 + 1/2 + … + 1/6 = 49/20, so a − b = 29.

The answer is a − b. ``solve`` adds over the lcm; ``check`` adds fractions."""

from fractions import Fraction

PARAMS = {'n': 6}
ANSWER = 29
VARIANTS = [{'n': 4}, {'n': 8}, {'n': 3}]


def solve(n=6):
    from math import gcd, lcm
    L = lcm(*range(1, n + 1))
    num = sum(L // k for k in range(1, n + 1))
    g = gcd(num, L)
    return num // g - L // g


def check(n=6):
    s = sum(Fraction(1, k) for k in range(1, n + 1))
    return s.numerator - s.denominator
