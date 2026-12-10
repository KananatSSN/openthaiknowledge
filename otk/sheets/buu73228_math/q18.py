"""ข้อ 10 — y = (arcsin(3x) + cos³x)³: y′ = 3(arcsin(3x) + cos³x)²(3/√(1 − 9x²) − 3cos²x sin x).

The answer is y′ at x = 0.05, 0.1, 0.2 for arcsin(kx). ``check`` differentiates y numerically."""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {'k': 3.0}
VARIANTS = [{'k': 1.0}, {'k': 2.0}, {'k': 4.0}]
TOL = 1e-6


def solve(k=3.0):
    return tuple(3 * (math.asin(k * x) + math.cos(x) ** 3) ** 2 * (k / math.sqrt(1 - k * k * x * x) - 3 * math.cos(x) ** 2 * math.sin(x)) for x in (0.05, 0.1, 0.2))


def check(k=3.0):
    return tuple(deriv(lambda x: (math.asin(k * x) + math.cos(x) ** 3) ** 3, x) for x in (0.05, 0.1, 0.2))


ANSWER = solve()
