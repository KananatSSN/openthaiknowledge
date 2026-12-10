"""ข้อ 4 — both denominators are positive, so x² + 9 < 109, x² < 100 and x = −9, …, 9: 19 integers.

The answer is how many integers satisfy 1/(x² + c) > 1/N. ``check`` tests every integer in a window."""

import math
from fractions import Fraction

PARAMS = {'c': 9, 'N': 109}
ANSWER = 19
VARIANTS = [{'N': 110}, {'c': 1, 'N': 50}, {'c': 20, 'N': 21}]


def solve(c=9, N=109):
    m = N - c                                         # x² < m
    r = math.isqrt(m - 1) if m > 0 else -1
    return 2 * r + 1 if r >= 0 else 0


def check(c=9, N=109):
    return sum(1 for x in range(-1000, 1001) if Fraction(1, x * x + c) > Fraction(1, N))
