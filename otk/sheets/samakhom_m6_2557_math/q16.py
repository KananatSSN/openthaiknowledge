"""ข้อ 16 — B lies between C and V, so BC = 2r/3; 5 = AB ≤ r + 2r/3 gives r ≥ 3, with C on AB: C = 0.4·(3, 4) = (1.2, 1.6).

``A`` is the point (3, 4) and ``k`` the 2 of 2 : 1. ``check`` tries all directions of C."""
import math
from fractions import Fraction

PARAMS = {'A': (3, 4), 'k': 2}
ANSWER = (Fraction(6, 5), Fraction(8, 5))
TOL = 1e-4
VARIANTS = [{'k': 1}, {'A': (5, 12)}, {'A': (-8, 6), 'k': 3}]


def solve(A, k):
    part = Fraction(k, k + 1)
    return tuple(v * part / (1 + part) for v in A)


def check(A, k):
    part = k / (k + 1)

    def radius(t):
        lo, hi = 0.0, 1000.0
        for _ in range(60):
            r = (lo + hi) / 2
            C = (part * r * math.cos(t), part * r * math.sin(t))
            lo, hi = (r, hi) if math.dist(C, A) > r else (lo, r)
        return lo
    best = min((2 * math.pi * j / 720 for j in range(720)), key=radius)
    lo, hi = best - 0.02, best + 0.02
    for _ in range(60):
        p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (p, hi) if radius(p) > radius(q) else (lo, q)
    r = radius(lo)
    return part * r * math.cos(lo), part * r * math.sin(lo)
