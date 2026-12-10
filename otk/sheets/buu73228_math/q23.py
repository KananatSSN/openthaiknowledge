"""ข้อ 15 — ln y = x ln²x, so y′/y = ln²x + 2 ln x and y′ = x^(x ln x)(ln²x + 2 ln x).

The answer is y′ at x = 0.5, 1.5, 2 for y = x^(k x ln x). ``check`` differentiates y numerically."""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {'k': 1.0}
VARIANTS = [{'k': 2.0}, {'k': 0.5}, {'k': -1.0}]
TOL = 1e-6


def solve(k=1.0):
    return tuple(x ** (k * x * math.log(x)) * k * (math.log(x) ** 2 + 2 * math.log(x)) for x in (0.5, 1.5, 2.0))


def check(k=1.0):
    return tuple(deriv(lambda x: x ** (k * x * math.log(x)), x) for x in (0.5, 1.5, 2.0))


ANSWER = solve()
