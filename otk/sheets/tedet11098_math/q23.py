"""ข้อ 23 — Each foot halves the distance along OA: 48, 24, 12, 6.

``check`` drops the perpendiculars with coordinates; s is the 24 of AB = 24√2."""
from fractions import Fraction
from math import sqrt

PARAMS = {'s': 24}
ANSWER = 18
VARIANTS = [{'s': 40}]


def solve(s=24):
    return Fraction((2 * s) ** 2, 8 ** 2) / 2


def check(s=24):
    x = s * sqrt(2)                              # B = (x, 0), OA is the line y = x
    for _ in range(2):
        x = x / 2                                # the foot on OA is (x/2, x/2), above the next foot on OB
    foot = x / 2
    return round(x * foot / 2, 9)

