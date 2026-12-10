"""ข้อ 25 — f(r, θ) = c − r cos θ (the height c − x in polar form). The answer is the coefficients of
(1, r cos θ): (16, −1). ``check`` evaluates the height c − x at polar sample points and fits.
"""

import math

from otk.sheets._shared.calculus import project

PARAMS = {"R": 1.5, "c": 16.0}
ANSWER = (16.0, -1.0)
VARIANTS = [{"c": 10.0}, {"R": 2.0}, {"c": 5.0, "R": 1.0}]
TOL = 1e-9


def solve(R=1.5, c=16.0):
    return (c, -1.0)


def check(R=1.5, c=16.0):
    pts = [(R * k / 5, 2 * math.pi * j / 7) for k in range(1, 5) for j in range(7)]

    def height(r, t):
        x = r * math.cos(t)
        return c - x

    return project(range(len(pts)), [height(*p) for p in pts],
                   [lambda i: 1.0, lambda i: pts[i][0] * math.cos(pts[i][1])])
