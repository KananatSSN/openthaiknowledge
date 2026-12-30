"""ข้อ 19 — The rod takes 1/100 of the water's area: 99 mm.

``check`` computes the volumes in mm³ without π; h is the 100 mm."""
from fractions import Fraction

PARAMS = {'h': 100}
ANSWER = 99
VARIANTS = [{'h': 200}]


def solve(h=100):
    return h * 99 // 100


def check(h=100):
    return Fraction(100 ** 2 * h - 10 ** 2 * h, 100 ** 2)

