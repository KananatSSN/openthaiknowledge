"""ข้อ 13 — y = sec³(cos(a − x)) (a = 5): with u = cos(a − x), u′ = sin(a − x), so y′ = 3 sec³u tan u · sin(a − x).

The answer is y′ at x = 0.0, 1.0, 2.0. ``check`` differentiates y numerically (``_num.deriv``).
"""

import math

from ._num import deriv

PARAMS = {"a": 5.0}
XS = (0.0, 1.0, 2.0)
VARIANTS = [{"a": 0.0}, {"a": 2.0}, {"a": -1.0}]
TOL = 1e-6


def _y(a=5.0):
    return lambda x: 1 / math.cos(math.cos(a - x)) ** 3


def solve(a=5.0):
    return tuple(3 / math.cos(math.cos(a - x)) ** 3 * math.tan(math.cos(a - x)) * math.sin(a - x) for x in XS)


def check(a=5.0):
    return tuple(deriv(_y(a), x) for x in XS)


ANSWER = solve()
