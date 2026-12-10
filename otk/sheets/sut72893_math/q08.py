"""ข้อ 8 — ∫₀^u x cos x dx = u sin u + cos u − 1 (u = math.pi / 2).

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"u": math.pi / 2}
ANSWER = math.pi / 2 - 1
VARIANTS = [{"u": 2.0}, {"u": math.pi}, {"u": 0.5}]


def solve(u=math.pi / 2):
    return u * math.sin(u) + math.cos(u) - 1


def check(u=math.pi / 2):
    return gauss(lambda x: x * math.cos(x), 0.0, u)
