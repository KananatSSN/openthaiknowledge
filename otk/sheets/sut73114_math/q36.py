"""ข้อ 36 — สมการแม่นตรง (a y e^{xy} + b y cos xy + 2c x) dx + (a x e^{xy} + b x cos xy + 2c y) dy = 0, y(x₀) = y₀ (a = b = c = 1, y(0) = 1).

Exact with F = a e^{xy} + b sin xy + c(x² + y²); the initial value fixes C = F(x₀, y₀) = 2. The answer
is (a, b, c, C) = (1, 1, 1, 2): e^{xy} + sin xy + x² + y² = 2. ``check`` fits line integrals from
the origin (where F = a) and evaluates C the same way.
"""

import math

from otk.sheets._shared.calculus import potential, project

PARAMS = {"a": 1.0, "b": 1.0, "c": 1.0, "x0": 0.0, "y0": 1.0}
ANSWER = (1.0, 1.0, 1.0, 2.0)
VARIANTS = [{"y0": 2.0}, {"a": 2.0, "x0": 0.5}, {"b": -1.0, "c": 3.0}]
TOL = 1e-8
POINTS = [(0.2 * i - 0.4, 0.2 * j - 0.4) for i in range(5) for j in range(5)]
BASIS = [lambda x, y: math.exp(x * y) - 1, lambda x, y: math.sin(x * y), lambda x, y: x * x + y * y]


def solve(a=1.0, b=1.0, c=1.0, x0=0.0, y0=1.0):
    return (a, b, c, a * math.exp(x0 * y0) + b * math.sin(x0 * y0) + c * (x0 * x0 + y0 * y0))


def check(a=1.0, b=1.0, c=1.0, x0=0.0, y0=1.0):
    def m(x, y):
        return a * y * math.exp(x * y) + b * y * math.cos(x * y) + 2 * c * x

    def n(x, y):
        return a * x * math.exp(x * y) + b * x * math.cos(x * y) + 2 * c * y

    values = [potential(m, n, x, y) for x, y in POINTS]
    fa, fb, fc = project(range(len(POINTS)), values, [lambda i, f=f: f(*POINTS[i]) for f in BASIS])
    return (fa, fb, fc, potential(m, n, x0, y0) + fa)
