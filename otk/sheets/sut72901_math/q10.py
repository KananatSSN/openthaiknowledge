"""ข้อ 10 — ∫₀^u tan(tan⁻¹x) dx = ∫₀^u x dx = u²/2 = 2 (u = 2). ``check``: Gauss–Legendre."""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"u": 2.0}
ANSWER = 2.0
VARIANTS = [{"u": 1.0}, {"u": 3.0}, {"u": -2.0}]


def solve(u=2.0):
    return u * u / 2


def check(u=2.0):
    return gauss(lambda x: math.tan(math.atan(x)), 0.0, u)
