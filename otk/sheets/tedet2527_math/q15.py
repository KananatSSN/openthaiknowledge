"""ข้อ 15 — The side has 9 radii, so 8 centres in a row.

``check`` places the centres; p is the 36."""
from fractions import Fraction

PARAMS = {'p': 36}
ANSWER = 64
VARIANTS = [{'p': 28}]


def solve(p=36):
    return (Fraction(p, 4) - 1) ** 2


def check(p=36):
    side, x, row = p / 4, 1, 0
    while x + 1 <= side:                         # a circle at x reaches to x + 1
        row += 1
        x += 1
    return row * row

