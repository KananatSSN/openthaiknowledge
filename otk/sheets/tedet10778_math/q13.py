"""ข้อ 13 — 2⁶⁸ : 2⁴⁵.

``check`` divides the large numbers; k is the power 34 of 4."""
from fractions import Fraction

PARAMS = {'k': 34}
ANSWER = 23
VARIANTS = [{'k': 33}]


def solve(k=34):
    e = (63, 2 * k, 54, 48, 45)
    return max(e) - min(e)


def check(k=34):
    v = (2 ** 63, 4 ** k, 8 ** 18, 16 ** 12, 32 ** 9)
    x, n = Fraction(max(v), min(v)), 0
    while x > 1:
        x /= 2
        n += 1
    return n

