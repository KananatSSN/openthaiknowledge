"""ข้อ 26 — u(x) ในการแปรผันตัวพารามิเตอร์ของ x²y″ + xy′ − y = k x ln x (k = 1), y₁ = x, y₂ = 1/x.

g = k ln x/x, W = −2/x: u′ = −y₂g/W = k ln x/(2x), u = k(ln x)²/4 = (ln x/2)². The answer is the
coefficient of (ln x)²: k/4 = 1/4. ``check`` integrates u′ numerically (finite-difference
Wronskian) from 1 and fits {(ln x)², ln x, 1}.
"""

import math

from otk.sheets._shared.calculus import gauss, project, sample

PARAMS = {"k": 1.0}
ANSWER = 0.25
VARIANTS = [{"k": 2.0}, {"k": -4.0}, {"k": 0.5}]
TOL = 1e-8


def solve(k=1.0):
    return k / 4


def wronskian(x, h=1e-5):
    return x * (-1 / x ** 2) - (1 / x) * ((x + h) - (x - h)) / (2 * h)


def check(k=1.0):
    xs = sample(1.0, 3.0)
    us = [gauss(lambda t: -(1 / t) * (k * math.log(t) / t) / wronskian(t), 1.0, x) for x in xs]
    return project(xs, us, [lambda x: math.log(x) ** 2, lambda x: math.log(x), lambda x: 1.0])[0]
