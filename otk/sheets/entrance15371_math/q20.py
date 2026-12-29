"""ข้อ 20 — 4 u · v = 50 − 26.

``check`` finds vectors that fit and multiplies them."""
from math import sqrt

PARAMS = {'s': 50, 'd': 26}
ANSWER = 6
VARIANTS = [{'s': 34}, {'d': 18}]


def solve(s=50, d=26):
    return (s - d) / 4


def check(s=50, d=26):
    # p = u + v on the X axis, q = u − v at right angles to it
    p, q = (sqrt(s), 0), (0, sqrt(d))
    u, v = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), ((p[0] - q[0]) / 2, (p[1] - q[1]) / 2)
    return u[0] * v[0] + u[1] * v[1]
