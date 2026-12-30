"""ข้อ 3 — 28, 27 and 24.

``check`` tries the numbers; p is the product with 3."""
from fractions import Fraction

PARAMS = {'p': 72}
ANSWER = 24
VARIANTS = [{'p': 78}]


def solve(p=72):
    return min(Fraction(56, 2), Fraction(81, 3), Fraction(p, 3))


def check(p=72):
    for x in range(1, 99):
        if x * 2 == 56 or x * 3 == 81 or 3 * x == p:
            return x
    return None

