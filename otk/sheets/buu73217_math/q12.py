"""ข้อ 12 — y = ln(xⁿ) + (ln x)ⁿ (n = 4): y′ = n/x + n(ln x)^{n−1}/x.

The answer is y′ at x = 1.5, 2.0, 3.0. ``check`` differentiates y numerically (``_num.deriv``).
"""

import math

from ._num import deriv

PARAMS = {"n": 4}
XS = (1.5, 2.0, 3.0)
VARIANTS = [{"n": 2}, {"n": 3}, {"n": 5}]
TOL = 1e-6


def _y(n=4):
    return lambda x: math.log(x ** n) + math.log(x) ** n


def solve(n=4):
    return tuple(n / x + n * math.log(x) ** (n - 1) / x for x in XS)


def check(n=4):
    return tuple(deriv(_y(n), x) for x in XS)


ANSWER = solve()
