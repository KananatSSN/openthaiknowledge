"""ข้อ 4 — the quotient is (x + 1)/(√(x² + 3) + 2) → 2/4.

``check`` takes values on both sides of 1."""
from math import sqrt

PARAMS = {'c': 3}
ANSWER = 0.5
TOL = 1e-6
VARIANTS = [{'c': 8}, {'c': 0}]


def solve(c=3):
    return 1 / sqrt(1 + c)


def check(c=3):
    near = [(sqrt(x * x + c) - sqrt(1 + c)) / (x - 1) for x in (1 + 1e-6, 1 - 1e-6)]
    return sum(near) / 2
