"""ข้อ 26 — ปริมาตร = ∬(c − x) dA over the disc = cπR² = 36π (the x term integrates to 0).

``check`` integrates in Cartesian form with x = R sin u.
"""

import math

from otk.sheets._shared.calculus import gauss2

PARAMS = {"R": 1.5, "c": 16.0}
ANSWER = 36 * math.pi
VARIANTS = [{"R": 2.0}, {"c": 10.0}, {"R": 1.0, "c": 5.0}]


def solve(R=1.5, c=16.0):
    return c * math.pi * R * R


def check(R=1.5, c=16.0):
    def f(u, s):
        x = R * math.sin(u)
        half = R * math.cos(u)
        return (c - x) * half * R * math.cos(u)

    return gauss2(f, -math.pi / 2, math.pi / 2, lambda u: -1.0, lambda u: 1.0)
