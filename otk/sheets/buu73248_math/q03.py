"""ข้อ 3 — (y e^{2xy} + x)dx + b x e^{2xy} dy = 0 แม่นตรงเมื่อ: M_y = e^{2xy}(1 + 2xy), N_x = b e^{2xy}(1 + 2xy), so b = 1;
then F = e^{2xy}/2 + x²/2, i.e. e^{2xy} + x² = C.

The answer is (b, coefficient of x² when e^{2xy} has coefficient 1) = (1, 1). ``check`` finds b by bisection on the
finite-difference gap M_y − N_x and the coefficient by fitting line integrals of the exact equation.
"""

import math

from otk.sheets._shared.calculus import potential, project

PARAMS = {"c": 1.0}
ANSWER = (1.0, 1.0)
VARIANTS = [{"c": 2.0}, {"c": 0.5}, {"c": -1.0}]
TOL = 1e-6
POINTS = [(0.25 * i - 0.5, 0.25 * j - 0.5) for i in range(5) for j in range(5)]


def solve(c=1.0):
    """c is the coefficient of x in M (x on the sheet): F = e^{2xy}/2 + c x²/2."""
    return (1.0, c)


def check(c=1.0):
    h = 1e-6
    x, y = 0.6, 0.4

    def gap(b):
        my = ((y + h) * math.exp(2 * x * (y + h)) - (y - h) * math.exp(2 * x * (y - h))) / (2 * h)
        nx = (b * (x + h) * math.exp(2 * (x + h) * y) - b * (x - h) * math.exp(2 * (x - h) * y)) / (2 * h)
        return my - nx

    lo, hi = -10.0, 10.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if gap(lo) * gap(mid) <= 0 else (mid, hi)
    b = (lo + hi) / 2

    def m(x, y):
        return y * math.exp(2 * x * y) + c * x

    def n(x, y):
        return b * x * math.exp(2 * x * y)

    vals = [potential(m, n, px, py) for px, py in POINTS]
    e, q = project(range(len(POINTS)), vals, [lambda i: math.exp(2 * POINTS[i][0] * POINTS[i][1]) - 1, lambda i: POINTS[i][0] ** 2])
    return (b, q / e)
