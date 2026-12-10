"""ข้อ 18 — y″ − k²y = 0, y(0) = y₀, y′(0) = v₀ (k = 2, y₀ = 2, v₀ = 0): y(x₁) at x₁ = ln 2.

y = y₀ cosh kx + (v₀/k) sinh kx = 2 cosh 2x, so y(ln 2) = 4 + 1/4 = 17/4.
``check`` integrates with RK4.
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"k": 2.0, "y0": 2.0, "v0": 0.0, "x1": math.log(2)}
ANSWER = 4.25
VARIANTS = [{"v0": 2.0}, {"x1": 0.5}, {"k": 1.0, "y0": 1.0}]
TOL = 1e-9


def solve(k=2.0, y0=2.0, v0=0.0, x1=math.log(2)):
    return y0 * math.cosh(k * x1) + v0 / k * math.sinh(k * x1)


def check(k=2.0, y0=2.0, v0=0.0, x1=math.log(2)):
    return rk4(lambda x, s: [s[1], k * k * s[0]], 0.0, [y0, v0], x1)[0]
