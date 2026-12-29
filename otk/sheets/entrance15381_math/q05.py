"""ข้อ 5 — the quotient is (x + 3)/((x − 2)(√(x² + 7) + 4)) → 6/8.

``check`` takes values on both sides of 3."""
from math import sqrt

PARAMS = {'c': 7}
ANSWER = 0.75
TOL = 1e-6
VARIANTS = [{'c': 0}, {'c': 16}]


def solve(c=7):
    return 6 / (2 * sqrt(9 + c))


def check(c=7):
    near = [(sqrt(x * x + c) - sqrt(9 + c)) / (x * x - 5 * x + 6) for x in (3 + 1e-6, 3 - 1e-6)]
    return sum(near) / 2
