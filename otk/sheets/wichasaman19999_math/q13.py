"""ข้อ 13 — the right side iz + 3 must be a non-negative real, so z = iy; then y² + 1 = 3 − y gives y = 1 or −2
(both with 3 − y ≥ 0), z = i or −2i, and the sum is −i.

The answer is the sum of the solutions of |z² − k| = iz + c, as (real, imaginary). ``solve`` uses the
quadratic in y; ``check`` scans y for roots of |(iy)² − k| − (c − y) and bisects."""

import math

PARAMS = {'k': 1, 'c': 3}
ANSWER = (0, -1)
TOL = 1e-8
VARIANTS = [{'c': 7}, {'k': 2, 'c': 8}, {'k': 3, 'c': 5}]


def solve(k=1, c=3):
    d = 1 - 4 * (k - c)                              # y² + y + (k − c) = 0 (k > 0)
    ys = [(-1 + s * math.sqrt(d)) / 2 for s in (1, -1)] if d >= 0 else []
    ys = [y for y in ys if c - y >= 0]
    return (0, sum(ys))


def check(k=1, c=3):
    f = lambda y: abs(-y * y - k) - (c - y)
    roots, y, step = [], -100.0, 0.001
    while y < 100:
        if f(y) * f(y + step) < 0:
            lo, hi = y, y + step
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if f(lo) * f(mid) <= 0 else (mid, hi)
            roots.append(lo)
        y += step
    return (0, sum(roots))
