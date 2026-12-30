"""ข้อ 19 — PR = 10, so RS = 10 · 10√3/20 = 5√3, and √3 times that is 15.

``check`` finds S on the line PQ with coordinates; pq is the 20."""
from math import hypot, sqrt

PARAMS = {'pq': 20}
ANSWER = 15
TOL = 1e-09
VARIANTS = [{'pq': 30}]


def solve(pq=20):
    return 30 * sqrt(pq * pq - 300) / pq


def check(pq=20):
    pr = sqrt(pq ** 2 - 300)
    q, p = (10 * sqrt(3), 0), (0, pr)                         # R = (0, 0)
    t = p[1] ** 2 / (p[1] ** 2 + q[0] ** 2)
    return sqrt(3) * hypot(t * q[0], (1 - t) * p[1])

