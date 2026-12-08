"""ข้อ 1 — ∫₀^{log_b c} bˣ dx (b = 2, c = 3) = (c − 1)/ln b = 2/ln 2.

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"b": 2.0, "c": 3.0}
ANSWER = 2 / math.log(2)
VARIANTS = [{"b": 3.0}, {"c": 5.0}, {"b": math.e, "c": 2.0}]


def solve(b=2.0, c=3.0):
    return (c - 1) / math.log(b)


def check(b=2.0, c=3.0):
    return gauss(lambda x: b ** x, 0.0, math.log(c) / math.log(b))
