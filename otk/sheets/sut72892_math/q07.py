"""ข้อ 7 — ∫₁^e ln x dx = 1 (ข้อ 6's family).

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"u": math.e}
ANSWER = 1.0
VARIANTS = [{"u": 2.0}, {"u": 3.0}, {"u": 0.5}]


def solve(u=math.e):
    return u * math.log(u) - u + 1


def check(u=math.e):
    return gauss(lambda x: math.log(x), 1.0, u)
