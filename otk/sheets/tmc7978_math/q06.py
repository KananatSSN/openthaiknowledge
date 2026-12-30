"""ข้อ 6 — w and y are similar triangles of different size, x = z, and x : y = w : z, so xz = wy: statements 2 and 3.

``check`` uses coordinates; top is the length of CD, the base has length 5."""
from fractions import Fraction

PARAMS = {'top': 3}
ANSWER = (2, 3)
VARIANTS = [{'top': 5}]


def solve(top=3):
    return (1, 2, 3) if top == 5 else (2, 3)


def check(top=3):
    a, b, c, d = (0, 0), (5, 0), (1 + top, 4), (1, 4)
    k = Fraction(5, 5 + top)                                # AP : AC
    p = (k * c[0], k * c[1])

    def area(u, v):
        return abs((u[0] - p[0]) * (v[1] - p[1]) - (u[1] - p[1]) * (v[0] - p[0])) / 2
    w, x, y, z = area(c, d), area(d, a), area(a, b), area(b, c)
    return tuple(n for n, ok in enumerate((w == y, x == z, x * z == w * y), 1) if ok)

