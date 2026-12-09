"""ข้อ 12 — y = cosh(3x + 1)^{n} + cos^{n}(3x + 1) (n = 10), read as (cosh(3x + 1))ⁿ to match the second term:
y′ = 3n cosh^{n−1}(3x + 1) sinh(3x + 1) − 3n cos^{n−1}(3x + 1) sin(3x + 1).

The answer is y′ at x = -0.5, -0.3, 0.0. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"n": 10}
XS = (-0.5, -0.3, 0.0)
VARIANTS = [{"n": 2}, {"n": 3}, {"n": 5}]
TOL = 1e-6
NOTE = ("The transcriber left this blank: cosh(3x + 1)^10 could mean cosh of (3x + 1)^10. Recorded as (cosh(3x + 1))^10, "
        "matching cos^10(3x + 1).")


def _y(n=10):
    return lambda x: math.cosh(3 * x + 1) ** n + math.cos(3 * x + 1) ** n


def solve(n=10):
    return tuple(3 * n * math.cosh(3 * x + 1) ** (n - 1) * math.sinh(3 * x + 1) - 3 * n * math.cos(3 * x + 1) ** (n - 1) * math.sin(3 * x + 1) for x in XS)


def check(n=10):
    return tuple(deriv(_y(n), x) for x in XS)


ANSWER = solve()
