"""ข้อ 9 — y = 3^(sinh x) − ln²(tan x): y′ = 3^(sinh x) ln 3 cosh x − 2 ln(tan x) sec²x/tan x = 3^(sinh x) ln 3 cosh x − 2 ln(tan x)/(sin x cos x).

The answer is y′ at x = 0.3, 0.7, 1.2 for base b. ``check`` differentiates y numerically."""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {'b': 3.0}
VARIANTS = [{'b': 2.0}, {'b': 10.0}, {'b': 0.5}]
TOL = 1e-6


def solve(b=3.0):
    return tuple(b ** math.sinh(x) * math.log(b) * math.cosh(x) - 2 * math.log(math.tan(x)) / (math.sin(x) * math.cos(x)) for x in (0.3, 0.7, 1.2))


def check(b=3.0):
    return tuple(deriv(lambda x: b ** math.sinh(x) - math.log(math.tan(x)) ** 2, x) for x in (0.3, 0.7, 1.2))


ANSWER = solve()
