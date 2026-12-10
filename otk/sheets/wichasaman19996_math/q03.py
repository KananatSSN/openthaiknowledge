"""ข้อ 3 — 9^(3x − 4) = 3^(6x − 8), so x² = 6x − 8, with solutions 2 and 4: the sum is 6.

The answer is the sum of the solutions of bˣ² = (bᵏ)^(Ax + B). ``check`` scans for roots and bisects."""

import math

PARAMS = {'b': 3, 'k': 2, 'A': 3, 'B': -4}
ANSWER = 6
TOL = 1e-8
VARIANTS = [{'B': -2}, {'k': 3, 'A': 1, 'B': 2}, {'b': 2, 'k': 1, 'A': 5, 'B': -6}]


def solve(b=3, k=2, A=3, B=-4):
    assert (k * A) ** 2 + 4 * k * B > 0
    return k * A                                    # x² − kAx − kB = 0


def check(b=3, k=2, A=3, B=-4):
    f = lambda x: x * x * math.log(b) - k * (A * x + B) * math.log(b)
    roots, x, step = [], -50.0, 0.001
    while x < 50:
        if f(x) * f(x + step) < 0:
            lo, hi = x, x + step
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if f(lo) * f(mid) <= 0 else (mid, hi)
            roots.append(lo)
        x += step
    return sum(roots)
