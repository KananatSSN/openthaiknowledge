"""ข้อ 14 — 2a − b = 6 and a + b = 8.

``check`` searches the fractions; k is the 3 of 3x."""
from fractions import Fraction

PARAMS = {'k': 3}
ANSWER = 8
VARIANTS = [{'k': 5}]


def solve(k=3):
    v = Fraction(k + 1, 2)
    a = (3 * v + 4 * v) / 3
    return 6 * (a - (4 * v - a))


def check(k=3):
    for i in range(-200, 201):
        for j in range(-200, 201):
            a, b = Fraction(i, 3), Fraction(j, 3)
            if (2 * a - b) / 3 == (a + b) / 4 == Fraction(k + 1, 2):
                return 6 * (a - b)
    return None

