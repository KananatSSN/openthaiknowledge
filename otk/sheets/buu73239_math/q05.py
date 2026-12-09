"""ข้อ 5 — y″ + 4y′ = 10eˣ, y(0) = 5, y′(0) = −6: y_p = 2eˣ (A + 4A = 10), y = C₁ + C₂e^{−4x} + 2eˣ with C₂ = 2, C₁ = 1:
y = 1 + 2e^{−4x} + 2eˣ.

The answer is (C₁, C₂, 2). ``check`` integrates the IVP by RK4 and projects the values on (1, e^{−4x}, eˣ).
"""

import math

from otk.sheets._shared.calculus import project, trajectory

PARAMS = {"y0": 5.0, "v0": -6.0}
ANSWER = (1.0, 2.0, 2.0)
VARIANTS = [{"y0": 0.0}, {"v0": 2.0}, {"y0": 3.0, "v0": 10.0}]
TOL = 1e-7


def solve(y0=5.0, v0=-6.0):
    c2 = (2 - v0) / 4
    return (y0 - 2 - c2, c2, 2.0)


def check(y0=5.0, v0=-6.0):
    xs = [i / 8 for i in range(9)]
    ys = trajectory(lambda x, s: [s[1], 10 * math.exp(x) - 4 * s[1]], 0.0, [y0, v0], xs)
    return project(xs, ys, [lambda x: 1.0, lambda x: math.exp(-4 * x), math.exp])
