"""ข้อ 16 (digest 19) — dy/dx = x²y/(1 − y²), y(x₀) = y₀ (x₀ = 3, y₀ = 1): separating, (1/y − y)dy = x²dx, so
ln y − y²/2 = x³/3 + C with C = −1/2 − 9 = −19/2.

The ODE is singular at the initial point (1 − y² = 0), so the answer records the solution's x where y = 0.5 and y = 0.8:
x = (3(ln y − y²/2 − C))^{1/3}. ``check`` integrates the inverse ODE dx/dy = (1 − y²)/(x²y), which is regular there, by RK4.
"""

import math

from otk.sheets._shared.calculus import trajectory

PARAMS = {"x0": 3.0}
YS = (0.8, 0.5)
VARIANTS = [{"x0": 2.0}, {"x0": 4.0}, {"x0": 1.5}]
TOL = 1e-8
NOTE = "Recorded as the points of the particular solution ln y − y²/2 = x³/3 − 19/2 where y = 0.8 and y = 0.5."


def solve(x0=3.0):
    C = -0.5 - x0 ** 3 / 3
    out = []
    for y in YS:
        v = 3 * (math.log(y) - y * y / 2 - C)
        out.append(math.copysign(abs(v) ** (1 / 3), v))
    return tuple(out)


def check(x0=3.0):
    return tuple(trajectory(lambda y, s: [(1 - y * y) / (s[0] ** 2 * y)], 1.0, [x0], YS, 2000))


ANSWER = solve()
