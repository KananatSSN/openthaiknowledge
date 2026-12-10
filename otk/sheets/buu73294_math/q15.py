"""ข้อ 13 — y = u⁻⁵ − 10, u = tan x, x = eᵗ − t²: dy/dt = −5u⁻⁶ · sec²x · (eᵗ − 2t) = −5 tan⁻⁶x sec²x (eᵗ − 2t).

The answer is dy/dt at t = 0, 0.5, 1 for the power n. ``check`` differentiates y(t) numerically."""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {'n': 5}
VARIANTS = [{'n': 2}, {'n': 3}, {'n': 1}]
TOL = 1e-6


def solve(n=5):
    return tuple(-n * math.tan(math.exp(x) - x * x) ** (-n - 1) / math.cos(math.exp(x) - x * x) ** 2 * (math.exp(x) - 2 * x) for x in (0.0, 0.5, 1.0))


def check(n=5):
    return tuple(deriv(lambda x: math.tan(math.exp(x) - x * x) ** -n - 10, x) for x in (0.0, 0.5, 1.0))


ANSWER = solve()
