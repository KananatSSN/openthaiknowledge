"""ข้อ 5 — 28 groups with 10 boys and 9 girls.

``check`` tries the numbers of groups; g is the 252 girls."""
from fractions import Fraction
from math import gcd

PARAMS = {'g': 252}
ANSWER = 19
VARIANTS = [{'g': 240}]


def solve(g=252):
    return Fraction(280 + g, gcd(280, g))


def check(g=252):
    n = next(n for n in range(280, 0, -1) if 280 % n == 0 and g % n == 0)
    return 280 // n + g // n

