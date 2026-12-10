"""ข้อ 1.14 — the vertex is on the x-axis when (2k + 3)² − 4k² = 12k + 9 = 0: k = −3/4.

The answer is k. ``check`` bisects the vertex height."""

from fractions import Fraction

PARAMS = {'c': 3}
ANSWER = -0.75
VARIANTS = [{'c': 2}, {'c': 6}, {'c': 1}]
TOL = 1e-9


def solve(c=3):
    return float(Fraction(-c * c, 4 * c))


def check(c=3):
    h = lambda k: k - (2 * k + c) ** 2 / (4 * k)
    lo, hi = -10.0, -1e-6
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (h(m) > 0) == (h(lo) > 0) else (lo, m)
    return lo
