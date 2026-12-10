"""ข้อ 19 — for a < 1: (1 − a) + 1 = 10 gives a = −8; for a ≥ 1: (a − 1)² = 9 gives a = 4. The sum is −4.

The answer is the sum of all a with f(a) = target. ``check`` scans for crossings and bisects."""

import math

PARAMS = {'target': 10}
ANSWER = -4
TOL = 1e-8
VARIANTS = [{'target': 5}, {'target': 2}, {'target': 50}]


def f(x):
    return abs(x - 1) + 1 if x < 1 else (x - 1) ** 2 + 1


def solve(target=10):
    roots = []
    if target > 1:
        roots += [2 - target, 1 + math.sqrt(target - 1)]
    return sum(roots)


def check(target=10):
    g = lambda x: f(x) - target
    roots, x, step = [], -200.0, 0.001
    while x < 200:
        if g(x) * g(x + step) < 0:
            lo, hi = x, x + step
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if g(lo) * g(mid) <= 0 else (mid, hi)
            roots.append(lo)
        x += step
    return sum(roots)
