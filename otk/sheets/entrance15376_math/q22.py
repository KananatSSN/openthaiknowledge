"""ข้อ 22 — |3 − 4 + c| = 5·2 gives c = 11 or −9; a positive X crossing needs c < 0; the area is c²/24.

``check`` tries whole c and measures the triangle."""
from fractions import Fraction as F

PARAMS = {'d': 2}
ANSWER = 3.375
VARIANTS = [{'d': 1}, {'d': 3}]


def solve(d=2):
    c = 1 - 5 * d
    return F(c * c, 2 * 3 * 4)


def check(d=2):
    for c in range(-100, 0):
        if abs(3 * 1 + 4 * -1 + c) == 5 * d:
            return F(-c, 3) * abs(F(-c, 4)) / 2
