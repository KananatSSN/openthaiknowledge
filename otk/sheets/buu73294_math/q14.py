"""ข้อ 12 — y = 2x^(−5/2) − 3ˣ − 2 csc x + 4 log₆ x: y′ = −5x^(−7/2) − 3ˣ ln 3 + 2 csc x cot x + 4/(x ln 6).

The answer is y′ at x = 0.5, 1, 2 for bases b and g. ``check`` differentiates y numerically."""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {'b': 3.0, 'g': 6.0}
VARIANTS = [{'b': 2.0}, {'g': 10.0}, {'b': 5.0, 'g': 2.0}]
TOL = 1e-6


def solve(b=3.0, g=6.0):
    return tuple(-5 * x ** -3.5 - b ** x * math.log(b) + 2 / math.sin(x) / math.tan(x) + 4 / (x * math.log(g)) for x in (0.5, 1.0, 2.0))


def check(b=3.0, g=6.0):
    return tuple(deriv(lambda x: 2 / x ** 2.5 - b ** x - 2 / math.sin(x) + 4 * math.log(x) / math.log(g), x) for x in (0.5, 1.0, 2.0))


ANSWER = solve()
