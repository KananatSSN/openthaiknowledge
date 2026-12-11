"""ข้อ 19 — log_x 16 = 4/log₂ x, so the inside equals 8: log₂(7x − 10) = 2 log₂ x, 7x − 10 = x², x = 2 or 5 (both valid
bases, 7x − 10 > 0). The sum is 7.

The answer is the sum of the solutions of log₂(log₂(ax − b) · log_x 16) = 3. ``check`` scans x > 1
and bisects on the original equation."""

import math

PARAMS = {'a': 7, 'b': 10}
ANSWER = 7
TOL = 1e-8
VARIANTS = [{'a': 9, 'b': 20}, {'a': 8, 'b': 15}, {'a': 10, 'b': 21}]


def solve(a=7, b=10):
    d = a * a - 4 * b                                # x² − ax + b = 0
    xs = [(a + s * math.sqrt(d)) / 2 for s in (1, -1)] if d >= 0 else []
    return sum(x for x in xs if x > 0 and x != 1 and a * x - b > 1)


def check(a=7, b=10):
    def f(x):
        inner = math.log2(a * x - b) * math.log(16, x)
        return math.log2(inner) - 3 if inner > 0 else None
    roots, x, step = [], max(1.0, b / a) + 1e-7, 0.0005
    while x < 60:
        u, v = f(x), f(x + step)
        if u is not None and v is not None and u * v < 0:
            lo, hi = x, x + step
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if f(lo) * f(mid) <= 0 else (mid, hi)
            roots.append(lo)
        x += step
    return sum(roots)
