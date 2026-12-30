"""ข้อ 5 — S₁ has the area (x + y)²/2, so S₂ has the area (x + y)² and the perimeter 4(x + y).

``check`` calculates with a diagonal; d is x + y."""
from math import sqrt

PARAMS = {'d': 5}
ANSWER = 20
TOL = 1e-6
VARIANTS = [{'d': 3}]


def solve(d=5):
    return 4 * d


def check(d=5):
    side1 = d / sqrt(2)
    return 4 * sqrt(2 * side1 ** 2)

