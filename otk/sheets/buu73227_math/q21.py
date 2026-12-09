"""ข้อ 21 — y = cosⁿ(x³ − 4x + 1) (n = 20): y′ = −n(3x² − 4)cos^{n−1}(x³ − 4x + 1)sin(x³ − 4x + 1).

The answer is y′ at x = 0.1, 0.25, 0.4. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"n": 20}
XS = (0.1, 0.25, 0.4)
VARIANTS = [{"n": 2}, {"n": 5}, {"n": 11}]
TOL = 1e-6


def _y(n=20):
    return lambda x: math.cos(x ** 3 - 4 * x + 1) ** n


def solve(n=20):
    return tuple(-n * (3 * x * x - 4) * math.cos(x ** 3 - 4 * x + 1) ** (n - 1) * math.sin(x ** 3 - 4 * x + 1) for x in XS)


def check(n=20):
    return tuple(deriv(_y(n), x) for x in XS)


ANSWER = solve()
