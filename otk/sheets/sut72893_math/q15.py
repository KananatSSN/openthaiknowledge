"""ข้อ 15 — ∫₀^u sin²x dx = u/2 − sin(2u)/4 (u = math.pi / 12).

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"u": math.pi / 12}
ANSWER = (math.pi - 3) / 24
VARIANTS = [{"u": math.pi / 6}, {"u": math.pi}, {"u": 1.0}]


def solve(u=math.pi / 12):
    return u / 2 - math.sin(2 * u) / 4


def check(u=math.pi / 12):
    return gauss(lambda x: math.sin(x) ** 2, 0.0, u)
