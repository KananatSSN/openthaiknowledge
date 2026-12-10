"""ข้อ 11 — x = |x² − 72| ≥ 0. Either x² − 72 = x (x = 9) or 72 − x² = x (x = 8); both check, so the sum is 17.

The answer is the sum of the solutions of |x² − c| = x. ``check`` scans for roots and bisects."""

import math

PARAMS = {'c': 72}
ANSWER = 17
TOL = 1e-8
VARIANTS = [{'c': 20}, {'c': 30}, {'c': 2}]


def solve(c=72):
    roots = set()
    for x in ((1 + math.sqrt(1 + 4 * c)) / 2, (-1 + math.sqrt(1 + 4 * c)) / 2):
        if x >= 0 and math.isclose(abs(x * x - c), x, abs_tol=1e-9):
            roots.add(round(x, 12))
    return sum(roots)


def check(c=72):
    f = lambda x: abs(x * x - c) - x
    roots, x, step = [], 0.0, 0.0007
    while x < 4 * math.sqrt(c) + 10:
        if f(x) * f(x + step) < 0:
            lo, hi = x, x + step
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if f(lo) * f(mid) <= 0 else (mid, hi)
            roots.append(lo)
        x += step
    return sum(roots)
