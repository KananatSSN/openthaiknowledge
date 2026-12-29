"""ข้อ 11 — 5k/√(k² + 1) ≤ k gives k² ≥ 24.

``check`` bisects on the discriminant."""
from math import sqrt

PARAMS = {'h': 5}                               # the centre is (h, 0)
ANSWER = 2 * sqrt(6)
VARIANTS = [{'h': 3}]


def solve(h=5):
    return sqrt(h * h - 1)


def check(h=5):
    lo, hi = 0.1, 50.0
    for _ in range(100):
        k = (lo + hi) / 2                       # (1 + k²)x² − 2hx + h² − k² = 0
        lo, hi = (k, hi) if 4 * h * h - 4 * (1 + k * k) * (h * h - k * k) < 0 else (lo, k)
    return lo
