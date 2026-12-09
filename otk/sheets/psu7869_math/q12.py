"""ข้อ 12 — the small square lies inside the large one; shaded : small = 3 : 1 means L² − s² = 3s², so L : s = 2 : 1.

The answer is L/s. ``check`` bisects on L."""

PARAMS = {'k': 3}
ANSWER = 2.0
VARIANTS = [{'k': 8}, {'k': 15}, {'k': 1}]
TOL = 1e-9


def solve(k=3):
    return (k + 1) ** 0.5


def check(k=3):
    lo, hi = 1.0, 100.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if m * m - 1 < k else (lo, m)
    return lo
