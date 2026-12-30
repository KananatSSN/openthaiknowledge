"""ข้อ 9 — 25 rows of 15.

``check`` compares areas; w is the width of the room in cm."""
from fractions import Fraction

PARAMS = {'w': 450}
ANSWER = 375
VARIANTS = [{'w': 360}]


def solve(w=450):
    return w // 18 * (1830 // 122)


def check(w=450):
    return Fraction(w * 1830, 18 * 122) if w % 18 == 0 and 1830 % 122 == 0 else None

