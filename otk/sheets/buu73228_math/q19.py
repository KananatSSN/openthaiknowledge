"""ข้อ 11 — y = cosh x · arctan(x²): y′ = sinh x arctan(x²) + 2x cosh x/(1 + x⁴).

The answer is y′ at x = 0.5, 1, 2 for arctan(xⁿ). ``check`` differentiates y numerically."""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {'n': 2}
VARIANTS = [{'n': 1}, {'n': 3}, {'n': 4}]
TOL = 1e-6


def solve(n=2):
    return tuple(math.sinh(x) * math.atan(x ** n) + n * x ** (n - 1) * math.cosh(x) / (1 + x ** (2 * n)) for x in (0.5, 1.0, 2.0))


def check(n=2):
    return tuple(deriv(lambda x: math.cosh(x) * math.atan(x ** n), x) for x in (0.5, 1.0, 2.0))


ANSWER = solve()
