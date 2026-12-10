"""ข้อ 14 — k e^{2x}cos y dx − e^{2x}sin y dy = 0 (k = 2): exact when M_y = −k e^{2x}sin y equals N_x = −2e^{2x}sin y, i.e.
k = 2; then F = e^{2x}cos y = C. The answer is (exact, coefficient of e^{2x}cos y in F) = (True, 1).

``check`` tests exactness by finite differences and fits line integrals on e^{2x}cos y.
"""

import math

from otk.sheets._shared.calculus import potential, project

PARAMS = {"s": 1.0}
ANSWER = (True, 1.0)
VARIANTS = [{"s": 2.0}, {"s": -1.0}, {"s": 0.5}]
TOL = 1e-8
POINTS = [(0.3 * i - 0.6, 0.3 * j - 0.6) for i in range(5) for j in range(5)]


def solve(s=1.0):
    """s scales the whole equation: F = s e^{2x}cos y."""
    return (True, s)


def check(s=1.0):
    def m(x, y):
        return s * 2 * math.exp(2 * x) * math.cos(y)

    def n(x, y):
        return -s * math.exp(2 * x) * math.sin(y)

    h = 1e-6
    exact = all(abs((m(x, y + h) - m(x, y - h)) / (2 * h) - (n(x + h, y) - n(x - h, y)) / (2 * h)) < 1e-5
                for x, y in POINTS[:5])
    vals = [potential(m, n, x, y) for x, y in POINTS]
    coef = project(range(len(POINTS)), vals, [lambda i: math.exp(2 * POINTS[i][0]) * math.cos(POINTS[i][1]), lambda i: 1.0])
    return (exact, coef[0])
