"""ข้อ 19 — y = cos x/log_b(sin kx) (b = 7, k = 7) = ln b · cos x/ln(sin kx):
y′ = −ln b (sin x ln(sin kx) + k cos x cot kx)/ln²(sin kx).

The answer is y′ at x = 0.05, 0.08, 0.1. ``check`` differentiates y numerically (``_num.deriv``).
"""

import math

from ._num import deriv

PARAMS = {"b": 7.0, "k": 7.0}
XS = (0.05, 0.08, 0.1)
VARIANTS = [{"b": 2.0}, {"k": 3.0}, {"b": 10.0, "k": 5.0}]
TOL = 1e-6


def _y(b=7.0, k=7.0):
    return lambda x: math.cos(x) * math.log(b) / math.log(math.sin(k * x))


def solve(b=7.0, k=7.0):
    return tuple(-math.log(b) * (math.sin(x) * math.log(math.sin(k * x)) + k * math.cos(x) / math.tan(k * x)) / math.log(math.sin(k * x)) ** 2 for x in XS)


def check(b=7.0, k=7.0):
    return tuple(deriv(_y(b, k), x) for x in XS)


ANSWER = solve()
