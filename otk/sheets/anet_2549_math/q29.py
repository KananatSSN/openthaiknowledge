"""ข้อ 29 — |u| = 5, so w = 2u = 6i + 8j and a + b = 14.

``u`` and ``size`` are the (3, 4) and 10. ``check`` stretches u until it has the size."""
import math

PARAMS = {'u': (3, 4), 'size': 10}
ANSWER = 14
VARIANTS = [{'size': 5}, {'u': (-5, 12), 'size': 26}, {'u': (8, -6)}]


def solve(u, size):
    return size * sum(u) / math.hypot(*u)


def check(u, size):
    lo, hi = 0.0, 100.0
    for _ in range(200):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if (t * u[0]) ** 2 + (t * u[1]) ** 2 < size * size else (lo, t)
    return lo * u[0] + lo * u[1]
