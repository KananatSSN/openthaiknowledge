"""ข้อ 8 — Sides 3, 5 and 12: the rectangle is 17 by 15.

``check`` adds up the squares; a is the area of the smallest."""
from fractions import Fraction

PARAMS = {'a': 9}
ANSWER = 255
VARIANTS = [{'a': 36}]


def solve(a=9):
    s = next(k for k in range(1, a + 1) if k * k == a)
    height = 5 * s
    return (4 * s + Fraction(height, 3)) * height


def check(a=9):
    # in units of the small side: 4 small, one of side 4, three of side 5/3
    return a * (4 + 16 + 3 * Fraction(25, 9))

