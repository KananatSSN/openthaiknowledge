"""ข้อ 16 — ∫₀^u sin²x dx = u/2 − sin(2u)/4 (u = math.pi / 4).

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"u": math.pi / 4}
ANSWER = (math.pi - 2) / 8
VARIANTS = [{"u": math.pi / 6}, {"u": math.pi}, {"u": 1.0}]


def solve(u=math.pi / 4):
    return u / 2 - math.sin(2 * u) / 4


def check(u=math.pi / 4):
    return gauss(lambda x: math.sin(x) ** 2, 0.0, u)
