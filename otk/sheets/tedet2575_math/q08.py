"""ข้อ 8 — 2 : 4 : 3, so 4/9 of 360°.

``check`` gives votes to the three; r is the 4 : 3."""
from fractions import Fraction

PARAMS = {'r': (4, 3)}
ANSWER = 160
VARIANTS = [{'r': (4, 9)}]


def solve(r=(4, 3)):
    return Fraction(360 * 2 * r[0], 3 * r[0] + 2 * r[1])


def check(r=(4, 3)):
    second = r[0] * 2
    first = second // 2
    third = second * r[1] // r[0]
    return 360 * second / (first + second + third)

