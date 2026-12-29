"""ข้อ 23 — Nothing with denominator 2 or 3 lies strictly between 2/3 and 1, but 3/4 does: n = 4.

Between k/(k + 1) and 1. ``check`` tries every fraction."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = 4
VARIANTS = [{'k': 1}, {'k': 4}, {'k': 7}]


def solve(k=2):
    return k + 2                                 # (n − 1)/n > k/(k + 1) needs n > k + 1


def check(k=2):
    low = Fraction(k, k + 1)
    return next(n for n in range(1, 100) if any(low < Fraction(m, n) < 1 for m in range(1, n)))
