"""ข้อ 23 — ประมาณ (1 + d)ⁿ + 2√(1 + d) (n = 20, d = 0.01) by the linear approximation of f(x) = xⁿ + 2√x at 1:
f(1) + f′(1)d = 3 + (n + 1)d = 3.21.

The answer is 3.21. ``check`` uses a numeric derivative of f at 1.
"""

import math

from ._num import deriv

PARAMS = {"n": 20, "d": 0.01}
ANSWER = 3.21
VARIANTS = [{"n": 10}, {"d": 0.02}, {"n": 5, "d": -0.01}]
TOL = 1e-8


def solve(n=20, d=0.01):
    return 3 + (n + 1) * d


def check(n=20, d=0.01):
    def f(x):
        return x ** n + 2 * math.sqrt(x)

    return f(1.0) + deriv(f, 1.0) * d
