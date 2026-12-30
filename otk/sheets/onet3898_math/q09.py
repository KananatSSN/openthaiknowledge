"""ข้อ 9 — Three quarters of the circle are 33, the rectangle keeps 48 − 14 = 34: 67.

``check`` measures the outline in small pieces; b is the 14."""
from fractions import Fraction

PARAMS = {'b': 14}
ANSWER = 67
VARIANTS = [{'b': 20}]


def solve(b=14):
    return 33 + 2 * (10 + b) - 14


def check(b=14):
    arc = sum(Fraction(22, 7) * 7 / 180 for _ in range(270))
    sides = (10 - 7) + b + 10 + (b - 7)
    return arc + sides

