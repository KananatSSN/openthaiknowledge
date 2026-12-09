"""ข้อ 23 — y″ + y = 0, y(0) = 2, y′(0) = 0: (s² + 1)Y − 2s = 0, Y = 2s/(s² + 1), y = 2 cos t.

The answer is y at t = 1, 2, 3. ``solve`` uses y = y₀cos t + v₀sin t; ``check`` integrates the IVP by RK4.
"""

import math

from otk.sheets._shared.calculus import trajectory

PARAMS = {"y0": 2.0, "v0": 0.0}
TS = (1.0, 2.0, 3.0)
VARIANTS = [{"y0": 0.0, "v0": 1.0}, {"v0": -3.0}, {"y0": -1.0, "v0": 2.0}]
TOL = 1e-8


def solve(y0=2.0, v0=0.0):
    return tuple(y0 * math.cos(t) + v0 * math.sin(t) for t in TS)


def check(y0=2.0, v0=0.0):
    return tuple(trajectory(lambda t, s: [s[1], -s[0]], 0.0, [y0, v0], TS))


ANSWER = solve()
