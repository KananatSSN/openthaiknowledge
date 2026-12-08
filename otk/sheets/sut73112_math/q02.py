"""ข้อ 2 — ผลเฉลยทั่วไปของ y′ − y/x = k x sin x (k = 1).

(y/x)′ = k sin x, so y = cx − k x cos x. The answer is the coefficient of x cos x: −1
(y = cx − x cos x). ``check`` integrates with RK4 and fits y to {x, x cos x}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"k": 1.0}
ANSWER = -1.0
VARIANTS = [{"k": 2.0}, {"k": -0.5}, {"k": 3.0}]
TOL = 1e-7


def solve(k=1.0):
    return -k


def check(k=1.0):
    xs = sample(1.0, 2.5)
    ys = trajectory(lambda x, s: [s[0] / x + k * x * math.sin(x)], 1.0, [0.4], xs)
    return project(xs, ys, [lambda x: x, lambda x: x * math.cos(x)])[1]
