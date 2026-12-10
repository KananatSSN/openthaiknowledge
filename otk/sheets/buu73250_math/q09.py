"""ข้อ 9 — y″ − 2y′ + y = 0, y(0) = y₀, y′(0) = v₀ (3, 1): y = (a + bx)eˣ with a = y₀, a + b = v₀: (3 − 2x)eˣ.

The answer is (a, b) = (3, −2). ``check`` integrates with RK4 and fits {eˣ, x eˣ}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"y0": 3.0, "v0": 1.0}
ANSWER = (3.0, -2.0)
VARIANTS = [{"y0": 0.0}, {"v0": 5.0}, {"y0": -1.0, "v0": 2.0}]
TOL = 1e-7


def solve(y0=3.0, v0=1.0):
    return (y0, v0 - y0)


def check(y0=3.0, v0=1.0):
    xs = sample(0.0, 1.0)
    ys = trajectory(lambda x, s: [s[1], 2 * s[1] - s[0]], 0.0, [y0, v0], xs)
    return project(xs, ys, [lambda x: math.exp(x), lambda x: x * math.exp(x)])
