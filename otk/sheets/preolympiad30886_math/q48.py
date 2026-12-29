"""ข้อ 48 — One part is 17, so a + b = 5·17 = 85.

a : b = p : q and a − b = d. ``check`` searches."""
from fractions import Fraction

PARAMS = {'p': 3, 'q': 2, 'd': 17}
ANSWER = 85
VARIANTS = [{'d': 9}, {'p': 7, 'd': 20}, {'p': 9, 'q': 4, 'd': 35}]


def solve(p=3, q=2, d=17):
    return Fraction(d * (p + q), p - q)


def check(p=3, q=2, d=17):
    return next(b + d + b for b in range(1, 1000) if q * (b + d) == p * b)
