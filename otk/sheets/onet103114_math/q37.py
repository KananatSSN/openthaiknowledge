"""ข้อ 37 — 16 − 6x − x² = (2 − x)(8 + x) ≥ 0 for −8 ≤ x ≤ 2: 11 whole numbers.

``check`` tries whole numbers."""
import math

PARAMS = {'c': 16, 'b': 6}
ANSWER = 11
VARIANTS = [{'c': 7}, {'b': 5, 'c': 10}, {'c': 27}]


def solve(c=16, b=6):
    r = math.sqrt(b * b + 4 * c)
    return math.floor((-b + r) / 2 + 1e-9) - math.ceil((-b - r) / 2 - 1e-9) + 1


def check(c=16, b=6):
    return sum(c - b * x - x * x >= 0 for x in range(-1000, 1001))
