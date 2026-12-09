"""ข้อ 3 — (x + sin y − cos y)dx + x(sin y + cos y)dy = 0: exact (M_y = N_x = cos y + sin y),
F = x²/2 + x sin y − x cos y = C. The answer is the coefficients of (x², x sin y, x cos y): (1/2, 1, −1).

``check`` takes line integrals from the origin and fits them on that basis.
"""

import math

from otk.sheets._shared.calculus import potential, project

PARAMS = {"a": 1.0}
ANSWER = (0.5, 1.0, -1.0)
VARIANTS = [{"a": 2.0}, {"a": -1.0}, {"a": 0.5}]
TOL = 1e-8
POINTS = [(0.4 * i - 0.8, 0.4 * j - 0.8) for i in range(5) for j in range(5)]
BASIS = [lambda x, y: x * x, lambda x, y: x * math.sin(y), lambda x, y: x * math.cos(y)]


def solve(a=1.0):
    """a scales the x in M: (a x + sin y − cos y)dx + …, F = a x²/2 + x sin y − x cos y."""
    return (a / 2, 1.0, -1.0)


def check(a=1.0):
    vals = [potential(lambda x, y: a * x + math.sin(y) - math.cos(y), lambda x, y: x * (math.sin(y) + math.cos(y)), x, y)
            for x, y in POINTS]
    return project(range(len(POINTS)), vals, [lambda i, f=f: f(*POINTS[i]) for f in BASIS])
