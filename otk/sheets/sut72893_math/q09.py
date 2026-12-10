"""ข้อ 9 — ∫₀^u 1/(1 + x²) dx (u = 1) = arctan u = π/4.

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"u": 1.0}
ANSWER = math.pi / 4
VARIANTS = [{"u": math.sqrt(3)}, {"u": 0.5}, {"u": 3.0}]


def solve(u=1.0):
    return math.atan(u)


def check(u=1.0):
    return gauss(lambda x: 1 / (1 + x * x), 0.0, u)
