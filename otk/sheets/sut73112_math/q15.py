"""ข้อ 15 — y_p ของ x²y″ + xy′ − y = kx: (k/2) x ln x (มีพจน์เอกพันธ์ −(k/4)x ตัดทิ้งได้). Answer k/2 = 2.

``check`` integrates the equation from y(1) = y′(1) = 0 with RK4 and fits the samples to
{x ln x, x, 1/x}; the x ln x coefficient is the one no homogeneous solution can supply.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"k": 4.0}
ANSWER = 2.0
VARIANTS = [{"k": 2.0}, {"k": -6.0}, {"k": 1.0}]
TOL = 1e-7


def solve(k=4.0):
    return k / 2


def check(k=4.0):
    xs = sample(1.0, 3.0)
    ys = trajectory(lambda x, s: [s[1], (k * x - x * s[1] + s[0]) / (x * x)], 1.0, [0.0, 0.0], xs)
    return project(xs, ys, [lambda x: x * math.log(x), lambda x: x, lambda x: 1 / x])[0]
