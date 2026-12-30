"""ข้อ 14 — 11 minutes in three days.

``check`` goes day by day; s is the minutes slow at the start."""
from fractions import Fraction

PARAMS = {'s': 15}
ANSWER = 4
VARIANTS = [{'s': 20}]


def solve(s=15):
    return s - 3 * Fraction(22, 6)


def check(s=15):
    thirds = 3 * s
    for day in range(1, 4):
        thirds -= 11
    return thirds // 3

