"""ข้อ 12 — bₙ ของ f = x บน (−π, 0), c บน (0, π) (c = π): bₙ = (1/π)[∫₋π⁰ x sin nx dx + ∫₀^π c sin nx dx]
= (1/π)[−π(−1)ⁿ/n + c(1 − (−1)ⁿ)/n] = (1 − 2(−1)ⁿ)/n for c = π.

The answer is b₁…b₄ = (3, −1/2, 1, −1/4). ``check`` integrates by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": math.pi}
ANSWER = (3.0, -0.5, 1.0, -0.25)
VARIANTS = [{"c": 1.0}, {"c": 0.0}, {"c": -2.0}]
TOL = 1e-9


def solve(c=math.pi):
    return tuple((-math.pi * (-1) ** n + c * (1 - (-1) ** n)) / (math.pi * n) for n in range(1, 5))


def check(c=math.pi):
    return tuple((gauss(lambda x: x * math.sin(n * x), -math.pi, 0.0) + gauss(lambda x: c * math.sin(n * x), 0.0, math.pi))
                 / math.pi for n in range(1, 5))
