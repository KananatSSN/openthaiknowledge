"""ข้อ 28 — When u and v are parallel, only their multiples can be written. The others hold for all vectors.

``check`` tests vectors with small whole coordinates."""
from fractions import Fraction as F
from itertools import product

PARAMS = {'free': False}                        # u and v in 5 are not parallel
ANSWER = '5'
VARIANTS = [{'free': True}]


def solve(free=False):
    return 'ไม่มี' if free else '5'


def check(free=False):
    V = list(product((-2, 0, 1, 3), repeat=2))

    def dot(a, b):
        return a[0] * b[0] + a[1] * b[1]
    one = all((dot((u[0] + v[0], u[1] + v[1]), (u[0] - v[0], u[1] - v[1])) == 0) == (dot(u, u) == dot(v, v)) for u in V for v in V)
    n = (F(3, 5), F(4, 5))
    two = all(dot(n, (u[0] - dot(u, n) * n[0], u[1] - dot(u, n) * n[1])) == 0 for u in V)
    three = True
    for b, c in ((4, 1), (2, 7)), ((-3, 5), (6, 0)):        # A is the origin; the medians from B and from C
        g = (F(b[0] + c[0], 3), F(b[1] + c[1], 3))
        for p, q in ((b, c), (c, b)):
            m = (F(q[0], 2) - p[0], F(q[1], 2) - p[1])
            three = three and m[0] * (g[1] - p[1]) == m[1] * (g[0] - p[0])
    four = all((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 == dot(a, a) + dot(b, b) for a in V for b in V if dot(a, b) == 0)
    five = all(u[0] * v[1] != u[1] * v[0] for u in V for v in V if not free or u[0] * v[1] != u[1] * v[0])
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four, five), 1) if not v) or 'ไม่มี'
