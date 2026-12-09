"""ข้อ 17 — f = (x + 1)²(cot x)^{ln x + 5}: logarithmic differentiation gives f′ = f·(2/(x + 1) + (ln x + 5)(−csc²x/cot x)
+ ln(cot x)/x).

The answer is y′ at x = 0.3, 0.6, 1.0. ``check`` differentiates y numerically (``_num.deriv``).
"""

import math

from ._num import deriv

PARAMS = {"m": 5.0}
XS = (0.3, 0.6, 1.0)
VARIANTS = [{"m": 0.0}, {"m": 2.0}, {"m": -1.0}]
TOL = 1e-6


def _y(m=5.0):
    return lambda x: (x + 1) ** 2 * (1 / math.tan(x)) ** (math.log(x) + m)


def solve(m=5.0):
    return tuple((x + 1) ** 2 * (1 / math.tan(x)) ** (math.log(x) + m) * (2 / (x + 1) + (math.log(x) + m) * (-1 / math.sin(x) ** 2 * math.tan(x)) + math.log(1 / math.tan(x)) / x) for x in XS)


def check(m=5.0):
    return tuple(deriv(_y(m), x) for x in XS)


ANSWER = solve()
