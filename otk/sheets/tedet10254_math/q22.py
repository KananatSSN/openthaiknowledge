"""ข้อ 22 — 179 and 187 seconds.

``check`` goes floor by floor; n is the last floor."""
from fractions import Fraction

PARAMS = {'n': 15}
ANSWER = 8
VARIANTS = [{'n': 20}]


def solve(n=15):
    jay = (n - 1) * Fraction(40, 4) + (n - 2) * 3
    suzy = (n - 1) * 5 + 9 * 13
    return abs(jay - suzy)


def check(n=15):
    jay, suzy = 0, 13 * 9
    for floor in range(2, n + 1):
        jay += 10 + 3 * (floor < n)
        suzy += 5
    return max(jay, suzy) - min(jay, suzy)

