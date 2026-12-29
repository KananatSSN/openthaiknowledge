"""ข้อ 38 — Dividing by √n leaves 1/(3√2).

``check`` takes a far term."""
from math import sqrt

PARAMS = {'k': 2}                               # 3√(kn)
ANSWER = 1 / (3 * sqrt(2))
VARIANTS = [{'k': 8}]
TOL = 1e-5


def solve(k=2):
    return 1 / (3 * sqrt(k))


def check(k=2):
    n = 1e40
    return (sqrt(n) + (n + 1) ** (1 / 3)) / (5 - n ** 0.25 + 3 * sqrt(k * n))
