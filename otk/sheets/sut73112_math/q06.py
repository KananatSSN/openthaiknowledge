"""ข้อ 6 — ผลเฉลยทั่วไปของ y′ = y/x + a (y/x)² (a = 1), x > 0.

With v = y/x: x v′ = a v², so −1/(a v) = ln x + c and y = K x/(ln x + c) with K = −1/a.
The answer is K = −1 (y = −x/(ln x + c)). ``check`` integrates with RK4 and fits x/y
against ln x: the slope is 1/K.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"a": 1.0}
ANSWER = -1.0
VARIANTS = [{"a": 2.0}, {"a": 0.5}, {"a": -1.0}]
TOL = 1e-7


def solve(a=1.0):
    return -1 / a


def check(a=1.0):
    xs = sample(1.0, 1.6)
    ys = trajectory(lambda x, s: [s[0] / x + a * (s[0] / x) ** 2], 1.0, [0.3], xs)
    slope, _ = project(xs, [x / y for x, y in zip(xs, ys)], [lambda x: math.log(x), lambda x: 1.0])
    return 1 / slope
