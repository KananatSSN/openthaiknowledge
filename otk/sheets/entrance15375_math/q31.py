"""ข้อ 31 — F = (0, −3) and FA = 5, so the length around is 5π.

The answer is the multiple of π. ``check`` finds F from a point of the curve: it is as far from F as from the directrix."""
from math import hypot

PARAMS = {'k': 12, 'A': (-4, 0)}
ANSWER = 5
VARIANTS = [{'k': 32, 'A': (-6, 0)}, {'A': (4, -6)}]


def solve(k=12, A=(-4, 0)):
    return hypot(A[0], A[1] + k / 4)


def check(k=12, A=(-4, 0)):
    X, Y = 5.0, -25.0 / k               # F = (0, −c), directrix y = c
    lo, hi = 0.0, 100.0
    for _ in range(100):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if hypot(X, Y + c) > c - Y else (lo, c)
    return hypot(A[0], A[1] + lo)
