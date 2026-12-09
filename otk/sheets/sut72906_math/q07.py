"""ข้อ 7 — ∫_a^1 ln x dx (a = 0, improper) = [x ln x − x]_a^1 = −1 − (a ln a − a) = −1. The check substitutes x = e^{−s}, s ∈ [0, 60].

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 0.0}
ANSWER = -1.0
VARIANTS = [{"a": 0.5}, {"a": 0.1}, {"a": 0.9}]
TOL = 1e-9


def solve(a=0.0):
    return -1.0 - (a * math.log(a) - a if a > 0 else 0.0)


def check(a=0.0):
    top = -math.log(a) if a > 0 else 60.0  # ln x dx = −s e^{−s} ds
    return sum(gauss(lambda s: -s * math.exp(-s), j * top / 30, (j + 1) * top / 30) for j in range(30))
