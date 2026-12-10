"""ข้อ 14 — F(x₁) for F = 3 ln|x − 1| − ln(x² + 1) − arctan x (the antiderivative with no added constant), x₁ = 0:
F(0) = 0.

``solve`` uses the partial-fraction antiderivative. ``check`` fits the coefficients of (ln|x − r|,
ln(x² + βx + γ), arctan((x + β/2)/m)) to quadratures of the integrand and evaluates that combination at x₁.
"""

import math

from otk.sheets.sut72892_math import q34
from otk.sheets.sut72892_math._pf import antiderivative

PARAMS = {"num": (1.0, 1.0, 4.0), "r": 1.0, "beta": 0.0, "gamma": 1.0, "x1": 0.0}
ANSWER = 0.0
VARIANTS = [{"x1": -1.0}, {"num": (2.0, 1.0, 3.0)}, {"r": 2.0, "x1": 0.5}]
TOL = 1e-7


def solve(num=(1.0, 1.0, 4.0), r=1.0, beta=0.0, gamma=1.0, x1=0.0):
    return antiderivative(num, r, beta, gamma, x1)


def check(num=(1.0, 1.0, 4.0), r=1.0, beta=0.0, gamma=1.0, x1=0.0):
    a, b, k = q34.check(num, r, beta, gamma)
    m = math.sqrt(gamma - beta * beta / 4)
    return a * math.log(abs(x1 - r)) + b * math.log(x1 * x1 + beta * x1 + gamma) + k * math.atan((x1 + beta / 2) / m)
