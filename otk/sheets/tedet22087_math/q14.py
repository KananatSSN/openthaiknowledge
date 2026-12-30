"""ข้อ 14 — The height is 8 · 6 ÷ 10 = 4.8 cm.

``check`` adds the three triangles; a is AD."""
from fractions import Fraction

PARAMS = {'a': 5}
ANSWER = 36
VARIANTS = [{'a': 10}]


def solve(a=5):
    return Fraction(8 * 6, 10) * (a + 10) / 2


def check(a=5):
    middle = 8 * 6 // 2
    return middle + middle * a / 10

