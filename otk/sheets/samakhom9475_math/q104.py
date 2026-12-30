"""ข้อ 104 — (√x + 3)/((x + 1)(√x + 2)) → 1/4, so a = 1/4 − 3/2 = −5/4.

``check`` takes the left limit numerically; d is the denominator 8."""
from math import sqrt

PARAMS = {'d': 8}
ANSWER = -5 / 4
VARIANTS = [{'d': 16}]
TOL = 1e-6


def solve(d=8):
    return 1 / 4 - 12 / d


def check(d=8):
    def f(x):
        return (x + sqrt(x) - 6) / (x * x - 3 * x - 4)
    h = 1e-4
    return 2 * f(4 - h) - f(4 - 2 * h) - 12 / d
