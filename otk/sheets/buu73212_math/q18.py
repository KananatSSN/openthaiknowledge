"""ข้อ 18 — y = 3u³ − 2u² + u, u = eˣ − c ln x (c = 5): by the chain rule y′ = (9u² − 4u + 1)(eˣ − c/x).

The answer is y′ at x = 0.5, 1.0, 2.0. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"c": 5.0}
XS = (0.5, 1.0, 2.0)
VARIANTS = [{"c": 1.0}, {"c": 0.0}, {"c": -2.0}]
TOL = 1e-6


def _y(c=5.0):
    return lambda x: 3 * (math.exp(x) - c * math.log(x)) ** 3 - 2 * (math.exp(x) - c * math.log(x)) ** 2 + math.exp(x) - c * math.log(x)


def solve(c=5.0):
    return tuple((9 * (math.exp(x) - c * math.log(x)) ** 2 - 4 * (math.exp(x) - c * math.log(x)) + 1) * (math.exp(x) - c / x) for x in XS)


def check(c=5.0):
    return tuple(deriv(_y(c), x) for x in XS)


ANSWER = solve()
