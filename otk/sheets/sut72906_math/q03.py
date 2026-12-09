"""ข้อ 3 — ∫₀^u x/(x² + 1) dx (u = 1) = ln(1 + u²)/2 = (ln 2)/2.

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"u": 1.0}
ANSWER = math.log(2) / 2
VARIANTS = [{"u": 2.0}, {"u": 0.5}, {"u": 3.0}]


def solve(u=1.0):
    return math.log(1 + u * u) / 2


def check(u=1.0):
    return gauss(lambda x: x / (x * x + 1), 0.0, u)
