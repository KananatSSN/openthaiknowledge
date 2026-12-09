"""ข้อ 6.1 (digest 18) — ∫₀¹∫₁ᵇ(x − y)/x² dx dy (b = 2) = ∫₀¹(ln b − y(1 − 1/b))dy = ln b − (1 − 1/b)/2 = ln 2 − 1/4.

The answer is the integral. ``check`` integrates by nested Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"b": 2.0}
ANSWER = math.log(2) - 0.25
VARIANTS = [{"b": 3.0}, {"b": 1.5}, {"b": 5.0}]
TOL = 1e-12


def solve(b=2.0):
    return math.log(b) - (1 - 1 / b) / 2


def check(b=2.0):
    return gauss(lambda y: gauss(lambda x: (x - y) / x ** 2, 1.0, b), 0.0, 1.0)
