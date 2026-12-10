"""ข้อ 2 — ∫₀^u sec³x tan x dx (u = π/3) = (sec³u − 1)/3 = 7/3.

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"u": math.pi / 3}
ANSWER = 7 / 3
VARIANTS = [{"u": math.pi / 4}, {"u": math.pi / 6}, {"u": 1.2}]


def solve(u=math.pi / 3):
    return ((1 / math.cos(u)) ** 3 - 1) / 3


def check(u=math.pi / 3):
    return gauss(lambda x: math.tan(x) / math.cos(x) ** 3, 0.0, u)
