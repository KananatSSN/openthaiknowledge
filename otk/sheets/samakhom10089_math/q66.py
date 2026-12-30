"""ข้อ 66 — |u + v|² = 7, |u − v|² = 1 and the dot product is 3 − 1 = 2: the cosine is 2/√7.

``check`` uses coordinates; the answer is the cosine and v is |v|."""
from math import cos, hypot, pi, sin, sqrt

PARAMS = {'v': 1}
ANSWER = 2 / 7 ** 0.5
VARIANTS = [{'v': 2}]


def solve(v=1):
    return (3 - v * v) / sqrt((3 + v * v) ** 2 - 9 * v * v)


def check(v=1):
    U, V = (sqrt(3), 0), (v * cos(pi / 6), v * sin(pi / 6))
    p, q = (U[0] + V[0], U[1] + V[1]), (U[0] - V[0], U[1] - V[1])
    return (p[0] * q[0] + p[1] * q[1]) / hypot(*p) / hypot(*q)
