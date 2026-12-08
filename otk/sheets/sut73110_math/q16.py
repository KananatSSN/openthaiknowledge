"""ข้อ 16 — ผลเฉลยทั่วไปของ (sin x) y′ − (cos x) y = k sin²x (k = 1): (y/sin x)′ = k, so y = (kx + c) sin x.

The answer is k = 1. ``check`` integrates with RK4 and fits y/sin x to {x, 1}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"k": 1.0}
ANSWER = 1.0
VARIANTS = [{"k": 2.0}, {"k": -1.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=1.0):
    return k


def check(k=1.0):
    xs = sample(0.5, 2.5)
    ys = trajectory(lambda x, s: [(math.cos(x) * s[0] + k * math.sin(x) ** 2) / math.sin(x)], 0.5, [0.3], xs)
    return project(xs, [y / math.sin(x) for x, y in zip(xs, ys)], [lambda x: x, lambda x: 1.0])[0]
