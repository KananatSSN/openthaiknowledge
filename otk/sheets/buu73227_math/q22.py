"""ข้อ 22 — y = e^{x/2} arctan((2x + 1)ⁿ) (n = 20, read literally as arctan of the power):
y′ = e^{x/2}(arctan((2x + 1)ⁿ)/2 + 2n(2x + 1)^{n−1}/(1 + (2x + 1)^{2n})).

The answer is y′ at x = -0.6, -0.5, -0.45. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"n": 20}
XS = (-0.6, -0.5, -0.45)
VARIANTS = [{"n": 1}, {"n": 3}, {"n": 6}]
TOL = 1e-6
NOTE = "Read literally as arctan((2x + 1)^20), the exponent printed after the parenthesis; (arctan(2x + 1))^20 would differ."


def _y(n=20):
    return lambda x: math.exp(x / 2) * math.atan((2 * x + 1) ** n)


def solve(n=20):
    return tuple(math.exp(x / 2) * (math.atan((2 * x + 1) ** n) / 2 + 2 * n * (2 * x + 1) ** (n - 1) / (1 + (2 * x + 1) ** (2 * n))) for x in XS)


def check(n=20):
    return tuple(deriv(_y(n), x) for x in XS)


ANSWER = solve()
