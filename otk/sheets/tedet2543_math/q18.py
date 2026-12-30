"""ข้อ 18 — 7m − 4w = 3,500 and m + w = 1,600.

``check`` tries the numbers of men; g is the growth 35."""
from fractions import Fraction

PARAMS = {'g': 35}
ANSWER = 963
VARIANTS = [{'g': 2}]


def solve(g=35):
    men = Fraction(100 * g + 4 * 1600, 11)
    return men * Fraction(107, 100)


def check(g=35):
    for men in range(1601):
        if 107 * men + 96 * (1600 - men) == 100 * (1600 + g):
            return Fraction(107 * men, 100)
    return None

