"""ข้อ 24 — 3 + 3 + 10u·v = 0 gives u·v = −3/5, and |5u − v|² = 25 + 1 + 6 = 32: 4√2.

``k`` and ``m`` are the 3 and 5. ``check`` turns v until the vectors are perpendicular."""
import math

PARAMS = {'k': 3, 'm': 5}
ANSWER = 4 * math.sqrt(2)
VARIANTS = [{'k': 2}, {'m': 1}, {'k': 4, 'm': -2}]


def solve(k, m):
    c = -2 * k / (k * k + 1)
    return math.sqrt(m * m + 1 - 2 * m * c)


def check(k, m):
    lo, hi = 0.0, math.pi
    for _ in range(200):
        t = (lo + hi) / 2
        c, s = math.cos(t), math.sin(t)
        lo, hi = (t, hi) if (k + c) * (1 + k * c) + k * s * s > 0 else (lo, t)
    return math.hypot(m - math.cos(lo), math.sin(lo))
