"""ข้อ 7 — ∫₀^u x cos x dx = u sin u + cos u − 1 (u = 1.0).

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"u": 1.0}
ANSWER = math.cos(1) + math.sin(1) - 1
VARIANTS = [{"u": 2.0}, {"u": math.pi}, {"u": 0.5}]


def solve(u=1.0):
    return u * math.sin(u) + math.cos(u) - 1


def check(u=1.0):
    return gauss(lambda x: x * math.cos(x), 0.0, u)
