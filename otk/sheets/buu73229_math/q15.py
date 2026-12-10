"""ข้อ 15 — y = cosⁿ(√(x² − x)) (n = 19, x > 1): y′ = −n(2x − 1)cos^{n−1}(√(x² − x))sin(√(x² − x))/(2√(x² − x)).

The answer is y′ at x = 1.5, 2.0, 3.0. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"n": 19}
XS = (1.5, 2.0, 3.0)
VARIANTS = [{"n": 1}, {"n": 2}, {"n": 6}]
TOL = 1e-6


def _y(n=19):
    return lambda x: math.cos(math.sqrt(x * x - x)) ** n


def solve(n=19):
    return tuple(-n * (2 * x - 1) * math.cos(math.sqrt(x * x - x)) ** (n - 1) * math.sin(math.sqrt(x * x - x)) / (2 * math.sqrt(x * x - x)) for x in XS)


def check(n=19):
    return tuple(deriv(_y(n), x) for x in XS)


ANSWER = solve()
