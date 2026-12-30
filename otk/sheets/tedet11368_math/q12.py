"""ข้อ 12 — 9 baht for each bag.

``check`` sells bag by bag; g is the gain."""
from fractions import Fraction

PARAMS = {'g': 63}
ANSWER = 7
VARIANTS = [{'g': 81}]


def solve(g=63):
    return Fraction(g, 18 - 3 * Fraction(12, 4))


def check(g=63):
    bags = money = 0
    while money < g:
        bags += 1
        money += 18 - (3 + 3 + 3)
    return bags

