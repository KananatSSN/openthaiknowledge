"""ข้อ 15 — y = (x¹⁰ + sec x)³⁰: y′ = 30(x¹⁰ + sec x)²⁹(10x⁹ + sec x tan x).

The answer is y′ at x = 0.1, 0.3, 0.5 for the outer power n. ``check`` differentiates y numerically."""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {'n': 30}
VARIANTS = [{'n': 2}, {'n': 10}, {'n': 5}]
TOL = 1e-6


def solve(n=30):
    return tuple(n * (x ** 10 + 1 / math.cos(x)) ** (n - 1) * (10 * x ** 9 + math.tan(x) / math.cos(x)) for x in (0.1, 0.3, 0.5))


def check(n=30):
    return tuple(deriv(lambda x: (x ** 10 + 1 / math.cos(x)) ** n, x) for x in (0.1, 0.3, 0.5))


ANSWER = solve()
