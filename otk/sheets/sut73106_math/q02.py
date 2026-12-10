"""ข้อ 2 — สมการแม่นตรง (a x cos y + b x² y) dx + ((b/3) x³ − (a/2) x² sin y − c y) dy = 0 (a = 2, b = 3, c = 1).

Both cross derivatives are b x² − a x sin y, so it is exact, with potential
F = (a/2) x² cos y + (b/3) x³ y − (c/2) y². The answer is the coefficients of
(x² cos y, x³ y, y²): (1, 1, −1/2), i.e. x² cos y + x³y − y²/2 = C.

``check`` computes F by line integrals from the origin and fits it to the three terms.
"""

import math

from otk.sheets._shared.calculus import potential, project

PARAMS = {"a": 2.0, "b": 3.0, "c": 1.0}
ANSWER = (1.0, 1.0, -0.5)
VARIANTS = [{"a": 4.0}, {"b": 6.0, "c": 2.0}, {"a": -2.0, "b": 1.5, "c": 3.0}]
TOL = 1e-8

BASIS = [lambda x, y: x * x * math.cos(y), lambda x, y: x ** 3 * y, lambda x, y: y * y]
POINTS = [(0.3 * i - 0.6, 0.4 * j - 0.8) for i in range(5) for j in range(5)]


def solve(a=2.0, b=3.0, c=1.0):
    return (a / 2, b / 3, -c / 2)


def check(a=2.0, b=3.0, c=1.0):
    def m(x, y):
        return a * x * math.cos(y) + b * x * x * y

    def n(x, y):
        return b / 3 * x ** 3 - a / 2 * x * x * math.sin(y) - c * y

    values = [potential(m, n, x, y) for x, y in POINTS]
    return project(range(len(POINTS)), values, [lambda i, f=f: f(*POINTS[i]) for f in BASIS])
