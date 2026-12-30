"""ข้อ 17 — 8m − 5w = 1,400 and m + w = 1,800.

``check`` tries the numbers of girls; g is the growth 14."""
from fractions import Fraction

PARAMS = {'g': 14}
ANSWER = 950
VARIANTS = [{'g': 27}]


def solve(g=14):
    girls = Fraction(8 * (1814 - g) - 100 * g, 13)
    return girls * Fraction(95, 100)


def check(g=14):
    old = 1814 - g
    for girls in range(old + 1):
        if 95 * girls + 108 * (old - girls) == 181400:
            return Fraction(95 * girls, 100)
    return None

