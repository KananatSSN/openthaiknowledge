"""ข้อ 5 — 19/(x + 2) > 2 > 0 forces x + 2 > 0, then 9 < 2(x + 2) < 19: x + 2 = 5, …, 9, so x = 3, …, 7: five integers.

The answer is how many integers satisfy p/(x + k) < m < q/(x + k). ``check`` tests every integer."""

import math
from fractions import Fraction

PARAMS = {'p': 9, 'q': 19, 'm': 2, 'k': 2}
ANSWER = 5
VARIANTS = [{'q': 30}, {'m': 3}, {'p': 4, 'q': 25, 'm': 1, 'k': -3}]


def solve(p=9, q=19, m=2, k=2):
    lo, hi = Fraction(p, m), Fraction(q, m)          # p/m < x + k < q/m, x + k > 0
    return max(0, math.ceil(hi) - 1 - math.floor(lo))


def check(p=9, q=19, m=2, k=2):
    return sum(1 for x in range(-1000, 1001) if x + k != 0 and Fraction(p, x + k) < m < Fraction(q, x + k))
