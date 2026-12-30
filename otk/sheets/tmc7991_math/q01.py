"""ข้อ 1 — Cancelling the fractions leaves x = 2021, which is not allowed: no solution.

``check`` tests a net of numbers without x = 2021; c is the number on the right side."""
from fractions import Fraction

PARAMS = {'c': 2021}
ANSWER = 0
VARIANTS = [{'c': 2022}]


def solve(c=2021):
    return 0 if c == 2021 else 1


def check(c=2021):
    count = 0
    for k in range(2000 * 4, 2050 * 4):
        x = Fraction(k, 4)
        if x != 2021:
            part = 2021 / (x - 2021)
            count += x - part == c - part
    return count
