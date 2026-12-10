"""ข้อ 19 — y′(x₁) for ข้อ 18's problem at x₁ = 1/2: y′ = 2k·cosh-part… = 4 sinh 1 = 2(e² − 1)/e.

y′ = k y₀ sinh kx + v₀ cosh kx. ``check`` integrates with RK4.
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"k": 2.0, "y0": 2.0, "v0": 0.0, "x1": 0.5}
ANSWER = 2 * (math.e ** 2 - 1) / math.e
VARIANTS = [{"v0": 2.0}, {"x1": 1.0}, {"k": 1.0, "y0": 1.0}]
TOL = 1e-9


def solve(k=2.0, y0=2.0, v0=0.0, x1=0.5):
    return k * y0 * math.sinh(k * x1) + v0 * math.cosh(k * x1)


def check(k=2.0, y0=2.0, v0=0.0, x1=0.5):
    return rk4(lambda x, s: [s[1], k * k * s[0]], 0.0, [y0, v0], x1)[1]
