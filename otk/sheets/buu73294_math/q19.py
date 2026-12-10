"""ข้อ 17 — y = (1 + e^(3x⁵ − 1))/ln(1 − 2x): by the quotient rule y′ = (15x⁴e^(3x⁵−1) ln(1 − 2x) + 2(1 + e^(3x⁵−1))/(1 − 2x))/ln²(1 − 2x).

The answer is y′ at x = −1, −0.5, 0.3 for the coefficient a in e^(ax⁵ − 1). ``check`` differentiates y numerically."""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {'a': 3.0}
VARIANTS = [{'a': 1.0}, {'a': 0.5}, {'a': 2.0}]
TOL = 1e-6


def solve(a=3.0):
    return tuple((5 * a * x ** 4 * math.exp(a * x ** 5 - 1) * math.log(1 - 2 * x) + 2 * (1 + math.exp(a * x ** 5 - 1)) / (1 - 2 * x)) / math.log(1 - 2 * x) ** 2 for x in (-1.0, -0.5, 0.3))


def check(a=3.0):
    return tuple(deriv(lambda x: (1 + math.exp(a * x ** 5 - 1)) / math.log(1 - 2 * x), x) for x in (-1.0, -0.5, 0.3))


ANSWER = solve()
