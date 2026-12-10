"""ข้อ 31 — สมการแม่นตรง (a y eˣ − b sin x sin y) dx + (a eˣ + b cos x cos y + 2c y) dy = 0 (a = b = c = 1).

Both cross derivatives are a eˣ − b sin x cos y; F = a y eˣ + b cos x sin y + c y². The answer is the
coefficients of (y eˣ, cos x sin y, y²): (1, 1, 1). ``check`` fits line integrals from the origin.
"""

import math

from otk.sheets._shared.calculus import potential, project

PARAMS = {"a": 1.0, "b": 1.0, "c": 1.0}
ANSWER = (1.0, 1.0, 1.0)
VARIANTS = [{"a": 2.0}, {"b": -1.0}, {"c": 0.0, "a": 3.0}]
TOL = 1e-8
POINTS = [(0.3 * i - 0.6, 0.3 * j - 0.6) for i in range(5) for j in range(5)]
BASIS = [lambda x, y: y * math.exp(x), lambda x, y: math.cos(x) * math.sin(y), lambda x, y: y * y]


def solve(a=1.0, b=1.0, c=1.0):
    return (a, b, c)


def check(a=1.0, b=1.0, c=1.0):
    def m(x, y):
        return a * y * math.exp(x) - b * math.sin(x) * math.sin(y)

    def n(x, y):
        return a * math.exp(x) + b * math.cos(x) * math.cos(y) + 2 * c * y

    values = [potential(m, n, x, y) for x, y in POINTS]
    return project(range(len(POINTS)), values, [lambda i, f=f: f(*POINTS[i]) for f in BASIS])
