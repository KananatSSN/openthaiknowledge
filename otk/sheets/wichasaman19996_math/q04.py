"""ข้อ 4 — 1 − x < −3/7 gives x > 10/7 and −3/7 < 7 − x gives x < 52/7, so x = 2, …, 7: six integers.

The answer is how many integers satisfy a − x < m < b − x. ``check`` tests every integer in a window."""

import math
from fractions import Fraction

PARAMS = {'a': 1, 'b': 7, 'm': Fraction(-3, 7)}
ANSWER = 6
VARIANTS = [{'m': Fraction(2, 5)}, {'b': 20}, {'a': -4, 'b': 3, 'm': Fraction(-1, 2)}]


def solve(a=1, b=7, m=Fraction(-3, 7)):
    lo, hi = a - m, b - m                         # open interval (lo, hi)
    return max(0, math.ceil(hi) - 1 - math.floor(lo))


def check(a=1, b=7, m=Fraction(-3, 7)):
    return sum(1 for x in range(-1000, 1000) if a - x < m < b - x)
