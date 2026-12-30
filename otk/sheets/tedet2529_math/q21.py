"""ข้อ 21 — The side has 10 steps of 4 cm, so 1 + 2 + … + 11 circles.

``check`` lays the circles; p is the 120 cm."""
from fractions import Fraction

PARAMS = {'p': 120}
ANSWER = 66
VARIANTS = [{'p': 96}]


def solve(p=120):
    n = Fraction(p, 12) + 1
    return n * (n + 1) / 2


def check(p=120):
    circles, row, around = 1, 1, 0
    while around < p:
        row += 1
        circles += row
        around += 3 * 4
    return circles if around == p else None

