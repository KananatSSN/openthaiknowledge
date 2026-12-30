"""ข้อ 13 — √(5² + 12²) = 13.

``check`` moves the point and searches the whole numbers; d is the 12."""
from math import sqrt

PARAMS = {'d': 12}
ANSWER = 13
TOL = 1e-09
VARIANTS = [{'d': 2.625}]


def solve(d=12):
    return sqrt(25 + d * d)


def check(d=12):
    b = complex(-1, 2) + 5 - 1j * d
    return abs(b - complex(-1, 2))

