"""ข้อ 3 — (sin θ + 2)(9 sin²θ − 1) = 0, so sin²θ = 1/9 and tan²θ = 1/8.

``check`` finds the angles numerically."""
from math import pi, sin, tan

PARAMS = {'k': 9}
ANSWER = 0.25
VARIANTS = [{'k': 4}, {'k': 16}]


def solve(k=9):
    return 2 / (k - 1)


def check(k=9):
    def f(t):
        s = sin(t)
        return k * s ** 3 + 2 * k * s * s - s - 2
    out = set()
    n = 997
    for i in range(n):
        lo, hi = -pi / 2 + pi * i / n, -pi / 2 + pi * (i + 1) / n
        if f(lo) * f(hi) < 0:
            for _ in range(100):
                t = (lo + hi) / 2
                lo, hi = (t, hi) if f(lo) * f(t) > 0 else (lo, t)
            out.add(round(2 * tan(lo) ** 2, 9))
    value, = out
    return value
