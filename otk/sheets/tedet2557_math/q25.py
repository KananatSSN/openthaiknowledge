"""ข้อ 25 — The diagonals are 10√3 and 10√2, so the area is 50√6.

``check`` adds two triangles from the coordinates; s is the edge 10."""
from fractions import Fraction
from math import hypot, sqrt

PARAMS = {'s': 10}
ANSWER = 56
VARIANTS = [{'s': 6}]


def solve(s=10):
    return Fraction(s * s, 2) + 6


def check(s=10):
    P, Q, R = (0, 0, 0), (s, s / 2, 0), (s, s, s)
    u = [b - a for a, b in zip(P, Q)]
    v = [b - a for a, b in zip(P, R)]
    cross = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    area = hypot(*cross)                        # twice the triangle PQR
    out = [(a, b) for b in range(2, 50) if all(b % (k * k) for k in range(2, 8)) for a in range(1, 200) if abs(a * sqrt(b) - area) < 1e-7]
    return sum(out[0]) if len(out) == 1 else None

