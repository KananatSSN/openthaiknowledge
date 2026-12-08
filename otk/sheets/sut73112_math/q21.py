"""ข้อ 21 — สมการแม่นตรง (a y e^{xy} + b sec²x sec y) dx + (a x e^{xy} + b tan x sec y tan y + 2c y) dy = 0 (a = b = c = 1).

Both cross derivatives are a(1 + xy)e^{xy} + b sec²x sec y tan y, so it is exact with
F = a e^{xy} + b tan x sec y + c y². The answer is the coefficients of (e^{xy}, tan x sec y, y²):
(1, 1, 1). ``check`` integrates from the origin (F(0, 0) = a, hence the basis e^{xy} − 1) and fits.
"""

import math

from otk.sheets._shared.calculus import potential, project

PARAMS = {"a": 1.0, "b": 1.0, "c": 1.0}
ANSWER = (1.0, 1.0, 1.0)
VARIANTS = [{"a": 2.0}, {"b": -1.0, "c": 3.0}, {"a": 0.5, "c": 0.0}]
TOL = 1e-8

BASIS = [lambda x, y: math.exp(x * y) - 1, lambda x, y: math.tan(x) / math.cos(y), lambda x, y: y * y]
POINTS = [(0.25 * i - 0.5, 0.25 * j - 0.5) for i in range(5) for j in range(5)]


def solve(a=1.0, b=1.0, c=1.0):
    return (a, b, c)


def check(a=1.0, b=1.0, c=1.0):
    def m(x, y):
        return a * y * math.exp(x * y) + b / (math.cos(x) ** 2 * math.cos(y))

    def n(x, y):
        return a * x * math.exp(x * y) + b * math.tan(x) * math.tan(y) / math.cos(y) + 2 * c * y

    values = [potential(m, n, x, y) for x, y in POINTS]
    return project(range(len(POINTS)), values, [lambda i, f=f: f(*POINTS[i]) for f in BASIS])
