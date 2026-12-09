"""ข้อ 2 — y″ − 6y′ − 7y = 0 (roots 7, −1), y(0) = y₀ = 0, y′(0) = v₀ = 1: c₁ + c₂ = y₀, 7c₁ − c₂ = v₀, so c₁ = (y₀ + v₀)/8,
c₂ = (7y₀ − v₀)/8: y = (e^{7x} − e^{−x})/8.

The answer is (c₁, c₂) for c₁e^{7x} + c₂e^{−x}. ``check`` integrates the IVP by RK4 and projects on (e^{7x}, e^{−x}).
"""

import math

from otk.sheets._shared.calculus import project, trajectory

PARAMS = {"y0": 0.0, "v0": 1.0}
ANSWER = (0.125, -0.125)
VARIANTS = [{"y0": 1.0}, {"v0": -7.0}, {"y0": 2.0, "v0": 3.0}]
TOL = 1e-7


def solve(y0=0.0, v0=1.0):
    return ((y0 + v0) / 8, (7 * y0 - v0) / 8)


def check(y0=0.0, v0=1.0):
    xs = [i / 10 for i in range(8)]
    ys = trajectory(lambda x, s: [s[1], 6 * s[1] + 7 * s[0]], 0.0, [y0, v0], xs, 1000)
    return project(xs, ys, [lambda x: math.exp(7 * x), lambda x: math.exp(-x)])
