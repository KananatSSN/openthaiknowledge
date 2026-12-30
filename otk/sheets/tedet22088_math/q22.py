"""ข้อ 22 — 7C = 31.5.

``check`` tries C in tenths of a kilogram; t is the whole weight."""
from fractions import Fraction

PARAMS = {'t': 26}
ANSWER = 8
VARIANTS = [{'t': 19}]


def solve(t=26):
    c = (t + Fraction(11, 2)) / 7
    return 3 * c - Fraction(11, 2)


def check(t=26):
    for c in range(1, 10 * t):
        b = 3 * c
        a = b - 55
        if a + b + c == 10 * t:
            return a / 10

