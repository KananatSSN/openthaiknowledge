"""ข้อ 37 — PQ × PR = (8, 4, 4), of length 4√6, so the area is 2√6.

``check`` uses Heron's formula."""
from math import dist, sqrt

PARAMS = {'z': 3}
ANSWER = 2 * 6 ** 0.5
VARIANTS = [{'z': 4}]


def solve(z=3):
    u, v = (1, 1, -3), (-1, 3, z - 4)
    cross = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    return sqrt(sum(x * x for x in cross)) / 2


def check(z=3):
    P, Q, R = (1, -1, 4), (2, 0, 1), (0, 2, z)
    a, b, c = dist(Q, R), dist(R, P), dist(P, Q)
    s = (a + b + c) / 2
    return sqrt(s * (s - a) * (s - b) * (s - c))
