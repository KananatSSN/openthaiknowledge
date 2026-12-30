"""ข้อ 11 — √(2.4² + 3.2²) = 4.

``check`` searches the tenths; n is the 3.2."""
from math import sqrt

PARAMS = {'n': 3.2}
ANSWER = 4
TOL = 1e-09
VARIANTS = [{'n': 1.0}]


def solve(n=3.2):
    return sqrt(2.4 ** 2 + n ** 2)


def check(n=3.2):
    return next(k / 10 for k in range(1, 100) if k * k == 24 * 24 + round(10 * n) ** 2)

