"""ข้อ 1.13 — 2mx² + (m − 5)x + 1 = mx becomes 2mx² − 5x + 1 = 0, which has two roots when 25 − 8m > 0 (m ≠ 0): m ≤ 3.

The answer is the largest integer m. ``check`` counts real roots with numpy."""

PARAMS = {'b': 5}
ANSWER = 3
VARIANTS = [{'b': 7}, {'b': 3}, {'b': 9}]


def solve(b=5):
    m = (b * b - 1) // 8
    while not (b * b - 8 * m > 0 and m != 0):
        m -= 1
    return m


def check(b=5):
    import numpy as np
    best = None
    for m in range(-50, 51):
        if m == 0:
            continue
        rs = np.roots([2 * m, -b, 1])
        if all(abs(r.imag) < 1e-12 for r in rs) and abs(rs[0] - rs[1]) > 1e-9:
            best = m
    return best
