"""ข้อ 13–15 — การแปรผันตัวพารามิเตอร์สำหรับ x²y″ + xy′ − y = k x (k = 4), y₁ = x, y₂ = 1/x.

In standard form g = k/x and W(x, 1/x) = −2/x, so u′ = −y₂g/W = k/(2x) and v′ = y₁g/W = −kx/2:
u = (k/2) ln x, v = −(k/4)x², and y_p = (k/2) x ln x − (k/4)x (the last term is homogeneous).
ข้อ 13's answer is the coefficient of ln x in u: k/2 = 2 (u = 2 ln x).

``check`` builds W by finite differences and integrates u′ = −y₂g/W numerically from 1,
then fits u to {ln x, 1}.
"""

import math

from otk.sheets._shared.calculus import gauss, project, sample

PARAMS = {"k": 4.0}
ANSWER = 2.0
VARIANTS = [{"k": 2.0}, {"k": -6.0}, {"k": 1.0}]
TOL = 1e-8


def solve(k=4.0):
    return k / 2


def wronskian(x, h=1e-5):
    y1, y2 = (lambda t: t), (lambda t: 1 / t)
    d1 = (y1(x + h) - y1(x - h)) / (2 * h)
    d2 = (y2(x + h) - y2(x - h)) / (2 * h)
    return y1(x) * d2 - y2(x) * d1


def check(k=4.0):
    xs = sample(1.0, 3.0)
    us = [gauss(lambda t: -(1 / t) * (k / t) / wronskian(t), 1.0, x) for x in xs]
    return project(xs, us, [lambda x: math.log(x), lambda x: 1.0])[0]
