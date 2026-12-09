"""ข้อ 11 — y = 5 sin x + (tan x)/2 − bˣ + x eˣ (b = 8): y′ = 5 cos x + sec²x/2 − bˣ ln b + eˣ + x eˣ.

The answer is y′ at x = 0.2, 0.7, 1.2. ``check`` differentiates y numerically (``_num.deriv``).
"""

import math

from ._num import deriv

PARAMS = {"b": 8.0}
XS = (0.2, 0.7, 1.2)
VARIANTS = [{"b": 2.0}, {"b": 3.0}, {"b": 0.5}]
TOL = 1e-6


def _y(b=8.0):
    return lambda x: 5 * math.sin(x) + math.tan(x) / 2 - b ** x + x * math.exp(x)


def solve(b=8.0):
    return tuple(5 * math.cos(x) + 1 / (2 * math.cos(x) ** 2) - b ** x * math.log(b) + math.exp(x) + x * math.exp(x) for x in XS)


def check(b=8.0):
    return tuple(deriv(_y(b), x) for x in XS)


ANSWER = solve()
