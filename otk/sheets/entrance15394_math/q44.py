"""ข้อ 44 — x² − x ≤ 30 gives x ≤ 6.

``check`` counts whole numbers."""
from math import floor, sqrt

PARAMS = {'c': 30}
ANSWER = 6
VARIANTS = [{'c': 42}]


def solve(c=30):
    return floor((1 + sqrt(1 + 4 * c)) / 2)


def check(c=30):
    return sum(x * x - x * 1 <= c for x in range(1, 1000))
