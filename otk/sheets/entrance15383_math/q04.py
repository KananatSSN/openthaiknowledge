"""ข้อ 4 — the centre is (−1, 4): |−5 + 48 − 4|/13.

``check`` walks from the centre to the line."""
from fractions import Fraction as F
from math import hypot

PARAMS = {'c': -4}
ANSWER = 3
VARIANTS = [{'c': 9}, {'c': 22}]


def solve(c=-4):
    return abs(5 * -1 + 12 * 4 + c) / 13


def check(c=-4):
    # the centre is halfway between the two points of the circle on any line through it: x² + 2x and y² − 8y
    x, y = F(-2, 2), F(8, 2)
    t = -(5 * x + 12 * y + c) / (5 ** 2 + 12 ** 2)
    assert 5 * (x + 5 * t) + 12 * (y + 12 * t) + c == 0
    return hypot(5 * t, 12 * t)
