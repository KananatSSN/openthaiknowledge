"""ข้อ 17 — x y′ = a x² + 2y (a = 1): (y/x²)′ = a/x, so y = x²(a ln|x| + C). The answer is the coefficient a of x² ln x: 1.

``check`` integrates with RK4 and fits {x² ln x, x²}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"a": 1.0}
ANSWER = 1.0
VARIANTS = [{"a": 3.0}, {"a": -2.0}, {"a": 0.5}]
TOL = 1e-7


def solve(a=1.0):
    return a


def check(a=1.0):
    xs = sample(1.0, 2.0)
    ys = trajectory(lambda x, s: [(a * x * x + 2 * s[0]) / x], 1.0, [0.3], xs)
    return project(xs, ys, [lambda x: x * x * math.log(x), lambda x: x * x])[0]
