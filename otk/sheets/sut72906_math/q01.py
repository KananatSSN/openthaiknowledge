"""ข้อ 1 — ∫₀^{π/2} sin^m x cos³x dx (m = 4) = 1/(m + 1) − 1/(m + 3) = 2/35.

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"m": 4}
ANSWER = 2 / 35
VARIANTS = [{"m": 2}, {"m": 1}, {"m": 6}]


def solve(m=4):
    return 1 / (m + 1) - 1 / (m + 3)


def check(m=4):
    return gauss(lambda x: math.sin(x) ** m * math.cos(x) ** 3, 0.0, math.pi / 2)
