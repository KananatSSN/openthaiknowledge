"""ข้อ 10 — The centres are √2 apart and each radius is 1/2: √2 − 1.

``check`` finds the points on the diagonal; side is the 2."""
from math import sqrt

PARAMS = {'side': 2}
ANSWER = 0.41421356237309515
TOL = 1e-09
VARIANTS = [{'side': 4}]


def solve(side=2):
    return (sqrt(2) - 1) * side / 2


def check(side=2):
    r = side / 4
    a, b = r + r * sqrt(0.5), 3 * r - r * sqrt(0.5)             # both coordinates of A and of B
    return sqrt(2 * (b - a) ** 2)

