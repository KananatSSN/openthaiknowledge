"""ข้อ 2 — y′ − 2xy = k x e^{x²}, y(x₀) = y₀ (k = 6, x₀ = 1, y₀ = 0).

With the integrating factor e^{−x²}: (y e^{−x²})′ = kx, so y = e^{x²}(A x² + B) with
A = k/2 and B = y₀e^{−x₀²} − kx₀²/2. The sheet's answer y = 3(x² − 1)e^{x²} is
(A, B) = (3, −3).

``check`` integrates the equation with RK4 from x₀ and fits y e^{−x²} to {x², 1}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"k": 6.0, "x0": 1.0, "y0": 0.0}
ANSWER = (3.0, -3.0)
VARIANTS = [{"k": 2.0, "x0": 0.0, "y0": 1.0}, {"k": 4.0, "x0": 0.5, "y0": 1.0}, {"k": -2.0, "y0": 2.0}]
TOL = 1e-7


def solve(k=6.0, x0=1.0, y0=0.0):
    return (k / 2, y0 * math.exp(-x0 * x0) - k * x0 * x0 / 2)


def check(k=6.0, x0=1.0, y0=0.0):
    xs = sample(x0, x0 + 0.8)
    ys = trajectory(lambda x, s: [2 * x * s[0] + k * x * math.exp(x * x)], x0, [y0], xs)
    return project(xs, [y * math.exp(-x * x) for x, y in zip(xs, ys)], [lambda x: x * x, lambda x: 1.0])
