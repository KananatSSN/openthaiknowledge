"""ข้อ 3 — the way is shortest when C lies on AB, whose slope is 2: m = 1 + 2·2 = 5.

``A``, ``B`` and ``x`` are printed. ``check`` narrows m."""
import math
from fractions import Fraction

PARAMS = {'A': (0, 1), 'B': (5, 11), 'x': 2}
ANSWER = 5
TOL = 1e-5
VARIANTS = [{'x': 4}, {'A': (-1, 3), 'B': (3, -4)}, {'B': (7, 1), 'x': 3}]


def solve(A, B, x):
    return A[1] + Fraction((B[1] - A[1]) * (x - A[0]), B[0] - A[0])


def check(A, B, x):
    way = lambda m: math.dist(A, (x, m)) + math.dist((x, m), B)
    lo, hi = -100.0, 100.0
    for _ in range(300):
        a, b = lo + (hi - lo) * 0.45, lo + (hi - lo) * 0.55
        lo, hi = (a, hi) if way(a) > way(b) else (lo, b)
    return (lo + hi) / 2
