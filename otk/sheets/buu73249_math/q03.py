"""ข้อ 3 — (y² − a x⁴)dx + (2xy + b y²)dy = 0 (a = 5, b = 3): exact (M_y = N_x = 2y), F = xy² − (a/5)x⁵ + (b/3)y³.

So xy² − x⁵ + y³ = C. The answer is the coefficients of (xy², x⁵, y³): (1, −1, 1). ``check`` takes line integrals
from the origin and fits them on that basis.
"""

from otk.sheets._shared.calculus import potential, project

PARAMS = {"a": 5.0, "b": 3.0}
ANSWER = (1.0, -1.0, 1.0)
VARIANTS = [{"a": 10.0}, {"b": 6.0}, {"a": -5.0, "b": 1.5}]
TOL = 1e-8
POINTS = [(0.3 * i - 0.6, 0.3 * j - 0.6) for i in range(5) for j in range(5)]
BASIS = [lambda x, y: x * y * y, lambda x, y: x ** 5, lambda x, y: y ** 3]


def solve(a=5.0, b=3.0):
    return (1.0, -a / 5, b / 3)


def check(a=5.0, b=3.0):
    def m(x, y):
        return y * y - a * x ** 4

    def n(x, y):
        return 2 * x * y + b * y * y

    vals = [potential(m, n, x, y) for x, y in POINTS]
    return project(range(len(POINTS)), vals, [lambda i, f=f: f(*POINTS[i]) for f in BASIS])
