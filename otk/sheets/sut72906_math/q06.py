"""ข้อ 6 — ∫₀^u x e^{2x} dx (u = 1) = e^{2u}(u/2 − 1/4) + 1/4 = (e² + 1)/4.

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"u": 1.0}
ANSWER = (math.e ** 2 + 1) / 4
VARIANTS = [{"u": 2.0}, {"u": 0.5}, {"u": -1.0}]


def solve(u=1.0):
    return math.exp(2 * u) * (u / 2 - 0.25) + 0.25


def check(u=1.0):
    return gauss(lambda x: x * math.exp(2 * x), 0.0, u)
