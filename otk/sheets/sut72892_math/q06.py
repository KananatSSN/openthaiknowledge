"""ข้อ 6–7 — ∫₁^u ln x dx = u ln u − u + 1; ข้อ 6 (u = 2): 2 ln 2 − 1 = ln 4 − 1.

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"u": 2.0}
ANSWER = math.log(4) - 1
VARIANTS = [{"u": math.e}, {"u": 3.0}, {"u": 0.5}]


def solve(u=2.0):
    return u * math.log(u) - u + 1


def check(u=2.0):
    return gauss(lambda x: math.log(x), 1.0, u)
