"""ข้อ 16 — With the side 1: a = 1.66, b = 1.96 and c = 1.21. The answer is the option number.

``check`` measures the parts of an octagon; m lists the numbers of corner triangles in a, b and c."""
from math import cos, pi, sin, sqrt

PARAMS = {'m': (1, 1, 2)}
ANSWER = 3
VARIANTS = [{'m': (3, 0, 1)}]


def solve(m=(1, 1, 2)):
    r, t = sqrt(2) / 2, 0.25
    a, b, c = 2 * r + m[0] * t, 1 + r + m[1] * t, r + m[2] * t
    order = tuple(sorted('abc', key=lambda s: -{'a': a, 'b': b, 'c': c}[s]))
    return (('a', 'b', 'c'), ('a', 'c', 'b'), ('b', 'a', 'c'), ('b', 'c', 'a'), ('c', 'b', 'a')).index(order) + 1


def check(m=(1, 1, 2)):
    P = [(cos(pi / 8 + pi * k / 4), sin(pi / 8 + pi * k / 4)) for k in range(8)]
    q = P[0][1]                                  # half of the side; P[0][0] is half of the width
    s = P[0][0]

    def box(x0, x1, y0, y1):
        return (x1 - x0) * (y1 - y0)

    def tri(k):
        u, v = P[k], P[k + 1]
        w = (min(u[0], v[0], key=abs), min(u[1], v[1], key=abs))
        return abs((v[0] - u[0]) * (w[1] - u[1]) - (w[0] - u[0]) * (v[1] - u[1])) / 2
    a = box(-s, -q, -q, q) + box(-q, q, q, s) + m[0] * tri(2)
    b = box(-q, q, -q, q) + box(-q, q, -s, -q) + m[1] * tri(4)
    c = box(q, s, -q, q) + m[2] * (tri(0) + tri(6)) / 2
    return 1 if a > b > c else 2 if a > c > b else 3 if b > a > c else 4 if b > c > a else 5

