"""ข้อ 29 — 8c + 56 = 126 gives c = 8.75, and x − y = 16c + 160.

``check`` works with quarter centimetres; p is the perimeter."""
from fractions import Fraction

PARAMS = {'p': 126}
ANSWER = 600
VARIANTS = [{'p': 120}]


def solve(p=126):
    c = Fraction(p - 56, 8)
    x = c ** 2 + (c + 4) ** 2 + (c + 12) ** 2
    y = c * (3 * c + 16)
    return 2 * x - 2 * y


def check(p=126):
    for c in range(1, 400):
        side = (c + 48, c + 16, c)
        outline = 2 * side[0] + 2 * sum(side)
        if outline == 4 * p:
            return sum(2 * s * (s - c) for s in side) / 16
