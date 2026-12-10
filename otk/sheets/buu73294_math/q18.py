"""ข้อ 16 — y = (x⁴ − 3x²)cos⁵(2x + 7): y′ = (4x³ − 6x)cos⁵(2x + 7) − 10(x⁴ − 3x²)cos⁴(2x + 7) sin(2x + 7).

The answer is y′ at x = 0.5, 1, 2 for the shift c in 2x + c. ``check`` differentiates y numerically."""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {'c': 7.0}
VARIANTS = [{'c': 0.0}, {'c': 1.0}, {'c': -3.0}]
TOL = 1e-6


def solve(c=7.0):
    return tuple((4 * x ** 3 - 6 * x) * math.cos(2 * x + c) ** 5 - 10 * (x ** 4 - 3 * x * x) * math.cos(2 * x + c) ** 4 * math.sin(2 * x + c) for x in (0.5, 1.0, 2.0))


def check(c=7.0):
    return tuple(deriv(lambda x: (x ** 4 - 3 * x * x) * math.cos(2 * x + c) ** 5, x) for x in (0.5, 1.0, 2.0))


ANSWER = solve()
