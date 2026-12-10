"""ข้อ 17 — L{A e^{αx} + B e^{βx}} (A = 4, α = 3, B = −3, β = 4).

A/(s − α) + B/(s − β) = ((A + B)s − (Aβ + Bα))/(s² − (α + β)s + αβ) = (s − 7)/(s² − 7s + 12).
The answer is (numerator coefficients, denominator coefficients), high power first:
((1, −7), (1, −7, 12)).

``check`` integrates the transform numerically at four values of s and fits the rational form.
"""

import math

from otk.sheets._shared.calculus import laplace, rational_fit

PARAMS = {"A": 4.0, "alpha": 3.0, "B": -3.0, "beta": 4.0}
ANSWER = ((1.0, -7.0), (1.0, -7.0, 12.0))
VARIANTS = [{"A": 1.0}, {"alpha": -2.0, "B": 2.0}, {"beta": 1.0, "A": 5.0}]
TOL = 1e-6


def solve(A=4.0, alpha=3.0, B=-3.0, beta=4.0):
    return ((A + B, -(A * beta + B * alpha)), (1.0, -(alpha + beta), alpha * beta))


def check(A=4.0, alpha=3.0, B=-3.0, beta=4.0):
    def f(t):
        return A * math.exp(alpha * t) + B * math.exp(beta * t)

    top = max(alpha, beta)
    values = [(s, laplace(f, s)) for s in (top + 2, top + 3, top + 4, top + 5)]
    return rational_fit(values, 1)
