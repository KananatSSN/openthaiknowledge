"""ข้อ 19 — n = 2 and m = 29, 31, 33.

``check`` tests all the fractions; h is the 40."""
from fractions import Fraction
from math import gcd

PARAMS = {'h': 40}
ANSWER = 93
VARIANTS = [{'h': 50}]


def solve(h=40):
    return sum(m for m in range(21, h) for n in range(-(-6 * m // 100), 7 * m // 100 + 1) if gcd(m, n) == 1)


def check(h=40):
    return sum({f.denominator for m in range(1, h) for n in range(1, m) if (f := Fraction(n, m)) and 20 < f.denominator < h and Fraction(6, 100) <= f <= Fraction(7, 100)})

