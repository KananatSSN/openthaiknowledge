"""ข้อ 12 — y′ = a eˣ + y, y(0) = y₀ (2, 2): (e^{−x}y)′ = a, so y = (a x + y₀)eˣ = (2x + 2)eˣ. The answer is (a, y₀) as the
coefficients of (x eˣ, eˣ). ``check`` integrates with RK4 and fits.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"a": 2.0, "y0": 2.0}
ANSWER = (2.0, 2.0)
VARIANTS = [{"a": -1.0}, {"y0": 0.0}, {"a": 3.0, "y0": -1.0}]
TOL = 1e-7


def solve(a=2.0, y0=2.0):
    return (a, y0)


def check(a=2.0, y0=2.0):
    xs = sample(0.0, 1.0)
    ys = trajectory(lambda x, s: [a * math.exp(x) + s[0]], 0.0, [y0], xs)
    return project(xs, ys, [lambda x: x * math.exp(x), lambda x: math.exp(x)])
