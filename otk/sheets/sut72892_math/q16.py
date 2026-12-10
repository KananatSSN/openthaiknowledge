"""ข้อ 16 — ∫_a^∞ 1/(1 + x²) dx (a = 1) = π/2 − arctan a = π/4. The check substitutes x = 1/t.

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 1.0}
ANSWER = math.pi / 4
VARIANTS = [{"a": 0.5}, {"a": math.sqrt(3)}, {"a": 3.0}]


def solve(a=1.0):
    return math.pi / 2 - math.atan(a)


def check(a=1.0):
    return gauss(lambda t: 1 / (t * t + 1), 0.0, 1 / a)
