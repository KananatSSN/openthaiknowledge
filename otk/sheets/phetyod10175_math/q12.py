"""ข้อ 12 — |4i + 9|z|²|² = 72|z|² gives (9|z|² − 4)² = 0, so |z| = 2/3.

The right side √(2 · 4 · 9) is the least possible value, so ``check`` finds the |z| of the minimum."""
from math import cos, sin, sqrt

PARAMS = {'m': 4, 'n': 9}
ANSWER = 2 / 3
VARIANTS = [{'m': 1}]
TOL = 1e-4


def solve(m=4, n=9):
    return sqrt(m / n)


def check(m=4, n=9):
    def value(r):
        z = complex(r * cos(0.7), r * sin(0.7))
        return abs(m * 1j / z + n * z.conjugate())
    lo, hi = 0.01, 10.0
    for _ in range(200):
        u, v = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, v) if value(u) < value(v) else (u, hi)
    assert abs(value(lo) - sqrt(2 * m * n)) < 1e-9
    return lo
