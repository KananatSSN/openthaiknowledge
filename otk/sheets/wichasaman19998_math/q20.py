"""ข้อ 20 — a turning point at (1, −9) makes y = (x − 1)² − 9, which is ≤ 0 on [−2, 4].

The answer is the interval (lo, hi). ``check`` bisects for the two roots of x² + bx + c with b = −2h,
c = h² + k."""

import math

PARAMS = {'h': 1, 'k': -9}
ANSWER = (-2, 4)
TOL = 1e-8
VARIANTS = [{'k': -16}, {'h': -3, 'k': -4}, {'h': 2, 'k': -2}]


def solve(h=1, k=-9):
    w = math.sqrt(-k)
    return (h - w, h + w)


def check(h=1, k=-9):
    b, c = -2 * h, h * h + k
    y = lambda x: x * x + b * x + c
    ends = []
    for lo, hi in ((-1e4, h), (h, 1e4)):
        for _ in range(300):
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if (y(lo) > 0) != (y(mid) > 0) else (mid, hi)
        ends.append(lo)
    return tuple(ends)
