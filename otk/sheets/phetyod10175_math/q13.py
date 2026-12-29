"""ข้อ 13 — AB × AC = (−6, 7, 4), of length √101, so the area is √101/2.

``check`` uses Heron's formula."""
from math import dist, sqrt

PARAMS = {'z': -2}
ANSWER = 101 ** 0.5 / 2
VARIANTS = [{'z': 0}]


def solve(z=-2):
    u, v = (1, 2, -2), (-2, 0, z - 1)
    cross = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    return sqrt(sum(x * x for x in cross)) / 2


def check(z=-2):
    A, B, C = (1, -1, 1), (2, 1, -1), (-1, -1, z)
    a, b, c = dist(B, C), dist(C, A), dist(A, B)
    s = (a + b + c) / 2
    return sqrt(s * (s - a) * (s - b) * (s - c))
