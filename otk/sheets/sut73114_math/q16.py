"""ข้อ 16 — ผลเฉลยทั่วไปของ y′ − y/x = k (k = 1): (y/x)′ = k/x, so y = k x ln x + c x.

The answer is the coefficient k = 1 of x ln x. ``check`` integrates with RK4 and fits y/x to {ln x, 1}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"k": 1.0}
ANSWER = 1.0
VARIANTS = [{"k": 2.0}, {"k": -1.0}, {"k": 0.5}]
TOL = 1e-7
NOTE = ("No printed option is exactly right: the general solution is y = x ln x + cx, while options 3 and 4 "
        "write the constant without x; the key leaves the item blank.")


def solve(k=1.0):
    return k


def check(k=1.0):
    xs = sample(1.0, 3.0)
    ys = trajectory(lambda x, s: [s[0] / x + k], 1.0, [0.5], xs)
    return project(xs, [y / x for x, y in zip(xs, ys)], [lambda x: math.log(x), lambda x: 1.0])[0]
