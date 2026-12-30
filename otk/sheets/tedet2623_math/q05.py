"""ข้อ 5 — The first shadow has a triangle with a right angle, the given one has three equal sides. The answer is the option number.

``check`` compares the sides of the triangles; o lists the corners of the triangles in slanted coordinates."""
from math import sqrt

PARAMS = {'o': (((0, 0), (2, 0), (-1, 2)), ((0, 0), (2, 0), (0, 2)), ((0, 0), (2, 0), (2, -2)), ((0, 0), (0, 2), (-2, 2)), ((0, 0), (-2, 2), (-2, 0)))}
ANSWER = 1
VARIANTS = [{'o': (((0, 0), (0, 2), (-2, 2)), ((0, 0), (2, 0), (0, 2)), ((0, 0), (2, 0), (-1, 2)), ((0, 0), (2, 0), (2, -2)), ((0, 0), (-2, 2), (-2, 0)))}]


def solve(o=(((0, 0), (2, 0), (-1, 2)), ((0, 0), (2, 0), (0, 2)), ((0, 0), (2, 0), (2, -2)), ((0, 0), (0, 2), (-2, 2)), ((0, 0), (-2, 2), (-2, 0)))):
    # in slanted coordinates (60° between the axes) the squared length is x² + xy + y²
    size = lambda p, r: (p[0] - r[0]) ** 2 + (p[0] - r[0]) * (p[1] - r[1]) + (p[1] - r[1]) ** 2
    out = [k for k, t in enumerate(o, 1) if len({size(t[i], t[i - 1]) for i in range(3)}) > 1]
    return out[0] if len(out) == 1 else None


def check(o=(((0, 0), (2, 0), (-1, 2)), ((0, 0), (2, 0), (0, 2)), ((0, 0), (2, 0), (2, -2)), ((0, 0), (0, 2), (-2, 2)), ((0, 0), (-2, 2), (-2, 0)))):
    point = lambda p: complex(p[0] + p[1] / 2, p[1] * sqrt(3) / 2)
    def right(t):
        a, b, c = map(point, t)
        return any(abs(((y - x) / (z - x)).real) < 1e-9 for x, y, z in ((a, b, c), (b, a, c), (c, a, b)))
    return [right(t) for t in o].index(True) + 1

