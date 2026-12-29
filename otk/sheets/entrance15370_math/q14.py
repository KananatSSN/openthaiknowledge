"""ข้อ 14 — tan θ = (2 − 1)/(1 + 2) = 1/3, so sec² θ = 1 + 1/9.

``check`` uses vectors from a point B on the line."""
from fractions import Fraction as F

PARAMS = {'m': 2, 'n': 1}
ANSWER = F(10, 9)
VARIANTS = [{'m': 3}, {'n': -1}]


def solve(m=2, n=1):
    return 1 + F(m - n, 1 + m * n) ** 2


def check(m=2, n=1):
    b = (F(1), F(m))
    a = (b[0] - b[1] / n, F(0))
    u, v = (-b[0], -b[1]), (a[0] - b[0], a[1] - b[1])
    return (u[0] ** 2 + u[1] ** 2) * (v[0] ** 2 + v[1] ** 2) / (u[0] * v[0] + u[1] * v[1]) ** 2
