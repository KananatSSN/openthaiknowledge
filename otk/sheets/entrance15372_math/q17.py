"""ข้อ 17 — det B = 4/3, and det(3 adj B) = 9 · 4/3.

``check`` writes B and its adjugate out."""
from fractions import Fraction as F

PARAMS = {'k': 2}
ANSWER = 12
VARIANTS = [{'k': 1}, {'k': 4}]


def solve(k=2):
    return F(9 * k * k, 3)


def check(k=2):
    a, b, c, d = 1, -1, 2, 1
    e = a * d - b * c
    B = (F(k * d, e), F(-k * b, e), F(-k * c, e), F(k * a, e))
    adj = [3 * v for v in (B[3], -B[1], -B[2], B[0])]
    return adj[0] * adj[3] - adj[1] * adj[2]
