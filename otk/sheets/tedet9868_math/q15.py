"""ข้อ 15 — 6 · 306 ÷ 18.

``check`` tries the numbers; m is the least common multiple."""
from fractions import Fraction
from math import gcd, lcm

PARAMS = {'m': 306}
ANSWER = 102
VARIANTS = [{'m': 90}]


def solve(m=306):
    return Fraction(6 * m, 18)


def check(m=306):
    return next(a for a in range(6, m + 1, 6) if gcd(a, 18) == 6 and lcm(a, 18) == m)

