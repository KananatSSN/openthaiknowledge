"""ข้อ 31 — สมการแม่นตรง (2e^{2(x+y)} + a) dx + (2e^{2(x+y)} + b) dy = 0 (a = 1, b = 2).

Both cross derivatives are 4e^{2(x+y)}; F = e^{2(x+y)} + a x + b y. The answer is the coefficients
of (e^{2(x+y)}, x, y): (1, 1, 2). ``check`` fits line integrals (basis e^{2(x+y)} − 1).
"""

import math

from otk.sheets._shared.calculus import potential, project

PARAMS = {"a": 1.0, "b": 2.0}
ANSWER = (1.0, 1.0, 2.0)
VARIANTS = [{"a": 3.0}, {"b": -1.0}, {"a": 0.0, "b": 5.0}]
TOL = 1e-8
POINTS = [(0.2 * i - 0.4, 0.2 * j - 0.4) for i in range(5) for j in range(5)]
BASIS = [lambda x, y: math.exp(2 * (x + y)) - 1, lambda x, y: x, lambda x, y: y]


def solve(a=1.0, b=2.0):
    return (1.0, a, b)


def check(a=1.0, b=2.0):
    values = [potential(lambda x, y: 2 * math.exp(2 * (x + y)) + a, lambda x, y: 2 * math.exp(2 * (x + y)) + b, x, y)
              for x, y in POINTS]
    return project(range(len(POINTS)), values, [lambda i, f=f: f(*POINTS[i]) for f in BASIS])
