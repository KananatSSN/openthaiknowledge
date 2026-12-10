"""ข้อ 3 — (2x + a) + (2y − b) y′ = 0 (a = 3, b = 2): exact/separable, x² + a x + y² − b y = C.

The answer is the coefficients of (x², x, y², y): (1, 3, 1, −2). ``check`` fits line integrals of M dx + N dy from the origin.
"""

from otk.sheets._shared.calculus import potential, project

PARAMS = {"a": 3.0, "b": 2.0}
ANSWER = (1.0, 3.0, 1.0, -2.0)
VARIANTS = [{"a": -1.0}, {"b": 5.0}, {"a": 0.5, "b": -3.0}]
TOL = 1e-8
POINTS = [(0.5 * i - 1.0, 0.5 * j - 1.0) for i in range(5) for j in range(5)]
BASIS = [lambda x, y: x * x, lambda x, y: x, lambda x, y: y * y, lambda x, y: y]


def solve(a=3.0, b=2.0):
    return (1.0, a, 1.0, -b)


def check(a=3.0, b=2.0):
    vals = [potential(lambda x, y: 2 * x + a, lambda x, y: 2 * y - b, x, y) for x, y in POINTS]
    return project(range(len(POINTS)), vals, [lambda i, f=f: f(*POINTS[i]) for f in BASIS])
