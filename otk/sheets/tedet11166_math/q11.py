"""ข้อ 11 — 24 cm are vertical.

``check`` builds the shape from its sides; p is the perimeter."""
from fractions import Fraction

PARAMS = {'p': 72}
ANSWER = 16
VARIANTS = [{'p': 76}]


def solve(p=72):
    return Fraction(p - 2 * 12, 2) - 8


def check(p=72):
    for ab in range(9, 99):
        # to the right: AB and 8; to the left as much; down 12 and up 12
        right, left = ab + 8, ab + 8
        if right + left + 12 + 12 == p:
            return ab

