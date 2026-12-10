"""ข้อ 13 — F(x₁) for F = 3 ln|x − 2| − ln(x² + 1) + 5 arctan x (the antiderivative with no added constant), x₁ = 1:
F(1) = 5π/4 − ln 2.

``check`` takes F(0) from the formula and adds ∫₀^{x₁} of the integrand by Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

from ._pf import antiderivative

PARAMS = {"num": (1.0, 9.0, -7.0), "r": 2.0, "beta": 0.0, "gamma": 1.0, "x1": 1.0}
ANSWER = 5 * math.pi / 4 - math.log(2)
VARIANTS = [{"x1": 0.5}, {"num": (2.0, 1.0, 3.0)}, {"r": 3.0, "x1": 2.0}]
TOL = 1e-9


def solve(num=(1.0, 9.0, -7.0), r=2.0, beta=0.0, gamma=1.0, x1=1.0):
    return antiderivative(num, r, beta, gamma, x1)


def check(num=(1.0, 9.0, -7.0), r=2.0, beta=0.0, gamma=1.0, x1=1.0):
    def integrand(x):
        return (num[0] * x * x + num[1] * x + num[2]) / ((x - r) * (x * x + beta * x + gamma))

    return antiderivative(num, r, beta, gamma, 0.0) + gauss(integrand, 0.0, x1)
