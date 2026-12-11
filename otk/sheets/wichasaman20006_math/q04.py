"""ข้อ 4 — (ma + b)·(ma − b) = m²|a|² − |b|² = 0, so m = |b|/|a| = 5/2.

``check`` builds a and b at an arbitrary angle and bisects the dot product in m."""
import math

PARAMS = {'A': 2, 'B': 5}
ANSWER = 2.5
TOL = 1e-9
VARIANTS = [{'A': 3, 'B': 6}, {'A': 4, 'B': 1}, {'A': 1, 'B': 7}]


def solve(A=2, B=5):
    return B / A


def check(A=2, B=5):
    a = (A, 0.0, 0.0)
    phi = 1.1
    b = (B * math.cos(phi), B * math.sin(phi) * 0.6, B * math.sin(phi) * 0.8)
    g = lambda m: sum((m * x + y) * (m * x - y) for x, y in zip(a, b))
    lo, hi = 0.0, 1.0
    while g(hi) < 0:
        hi *= 2
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if g(mid) < 0 else (lo, mid)
    return (lo + hi) / 2
