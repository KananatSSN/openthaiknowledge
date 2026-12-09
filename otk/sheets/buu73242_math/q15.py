"""ข้อ 15 — y″ + 16y = 0, y(0) = 1, y′(0) = 4: (s² + 16)Y = s + 4, y = cos 4t + sin 4t.

The answer is y at t = 0.5, 1, 2. ``solve`` uses y = y₀cos 4t + (v₀/4)sin 4t; ``check`` integrates the IVP by RK4.
"""

import math

from otk.sheets._shared.calculus import trajectory

PARAMS = {"y0": 1.0, "v0": 4.0}
TS = (0.5, 1.0, 2.0)
VARIANTS = [{"y0": 0.0}, {"v0": -2.0}, {"y0": 3.0, "v0": 1.0}]
TOL = 1e-8


def solve(y0=1.0, v0=4.0):
    return tuple(y0 * math.cos(4 * t) + v0 / 4 * math.sin(4 * t) for t in TS)


def check(y0=1.0, v0=4.0):
    return tuple(trajectory(lambda t, s: [s[1], -16 * s[0]], 0.0, [y0, v0], TS, 2000))


ANSWER = solve()
