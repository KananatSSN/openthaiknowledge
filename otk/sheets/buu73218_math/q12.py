"""ข้อ 12 — y = e³ + 5x^{1/2} + 7/xⁿ (n = 100): y′ = 5/(2√x) − 7n/x^{n+1}.

The answer is y′ at x = 1.0, 1.01, 1.05. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"n": 100}
XS = (1.0, 1.01, 1.05)
VARIANTS = [{"n": 2}, {"n": 5}, {"n": 50}]
TOL = 1e-6


def _y(n=100):
    return lambda x: math.e ** 3 + 5 * math.sqrt(x) + 7 / x ** n


def solve(n=100):
    return tuple(5 / (2 * math.sqrt(x)) - 7 * n / x ** (n + 1) for x in XS)


def check(n=100):
    return tuple(deriv(_y(n), x) for x in XS)


ANSWER = solve()
