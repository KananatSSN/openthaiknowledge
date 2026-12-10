"""ข้อ 10 — y = (√x − 1)/(√x + 1) + x^{k} (k = √2): y′ = 1/(√x(√x + 1)²) + k x^{k−1}.

The answer is y′ at x = 0.5, 1.0, 2.0. ``check`` differentiates y numerically (``_num.deriv``).
"""

import math

from ._num import deriv

PARAMS = {"k": math.sqrt(2)}
XS = (0.5, 1.0, 2.0)
VARIANTS = [{"k": 2.0}, {"k": 0.5}, {"k": -1.0}]
TOL = 1e-6


def _y(k=math.sqrt(2)):
    return lambda x: (math.sqrt(x) - 1) / (math.sqrt(x) + 1) + x ** k


def solve(k=math.sqrt(2)):
    return tuple(1 / (math.sqrt(x) * (math.sqrt(x) + 1) ** 2) + k * x ** (k - 1) for x in XS)


def check(k=math.sqrt(2)):
    return tuple(deriv(_y(k), x) for x in XS)


ANSWER = solve()
