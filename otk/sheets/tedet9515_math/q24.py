"""ข้อ 24 — ½x² + 2 − (x − 3) is smallest for x = 1: 4.5.

``check`` scans the graph; c is the 3."""
from fractions import Fraction

PARAMS = {'c': 3}
ANSWER = 180
VARIANTS = [{'c': 1}]


def solve(c=3):
    return 40 * (2 + c - Fraction(1, 2))


def check(c=3):
    return 40 * min(abs(Fraction(x * x, 200) + 2 - Fraction(x, 10) + c) for x in range(-200, 201))

