"""ข้อ 13 — 720 mm.

``check`` lets the hair grow month by month; y is the number of years."""
from fractions import Fraction

PARAMS = {'y': 6}
ANSWER = 72
VARIANTS = [{'y': 5}]


def solve(y=6):
    return Fraction(12 * y * 10, 10)


def check(y=6):
    cm = mm = 0
    for _ in range(12 * y):
        mm += 10
        if mm == 10:
            cm, mm = cm + 1, 0
    return cm

