"""ข้อ 26 — 75 and 90.

``check`` tries the first day; g is the daily growth."""
from fractions import Fraction

PARAMS = {'g': 5}
ANSWER = 15
VARIANTS = [{'g': 4}]


def solve(g=5):
    return g * Fraction(sum(range(7)), 7)


def check(g=5):
    first = next(x for x in range(1, 200) if sum(x + g * k for k in range(7)) == 630)
    return 630 // 7 - first

