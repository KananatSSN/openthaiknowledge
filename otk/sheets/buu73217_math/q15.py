"""ข้อ 15 — x = √t, y = t − a/√t (a = 1): dy/dx = (1 + (a/2)t^{−3/2})/(1/(2√t)) = 2x + a/x², so d²y/dx² = 2 − 2a/x³.

The answer is d²y/dx² at x = 1, 2: (0, 7/4). ``check`` writes y as a function of x (t = x²) and differentiates twice
numerically (``_num.deriv2``).
"""

import math

from ._num import deriv2

PARAMS = {"a": 1.0}
XS = (1.0, 2.0)
ANSWER = (0.0, 1.75)
VARIANTS = [{"a": 2.0}, {"a": -1.0}, {"a": 0.5}]
TOL = 1e-6


def solve(a=1.0):
    return tuple(2 - 2 * a / x ** 3 for x in XS)


def check(a=1.0):
    return tuple(deriv2(lambda x: x * x - a / math.sqrt(x * x), x) for x in XS)
