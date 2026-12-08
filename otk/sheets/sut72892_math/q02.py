"""ข้อ 2 — ∫₀^u 1/(p + qx) dx (p = 2, q = 3, u = 2) = ln((p + qu)/p)/q = (ln 4)/3.

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"p": 2.0, "q": 3.0, "u": 2.0}
ANSWER = math.log(4) / 3
VARIANTS = [{"u": 1.0}, {"q": 1.0}, {"p": 1.0, "u": 3.0}]


def solve(p=2.0, q=3.0, u=2.0):
    return math.log((p + q * u) / p) / q


def check(p=2.0, q=3.0, u=2.0):
    return gauss(lambda x: 1 / (p + q * x), 0.0, u)
