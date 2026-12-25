"""ข้อ 21 — with a = DA and d = DB: |a|² − |d|² = 4 and |a|²/9 − |d|² = −1, so |a|² = 45/8, |d|² = 13/8 and 2|a|² + 6|d|² = 21.

``p`` and ``q`` are the 4 and −1. ``check`` puts triangles with different angles at D in the plane."""
import math
from fractions import Fraction

PARAMS = {'p': 4, 'q': -1}
ANSWER = 21
VARIANTS = [{'p': 7}, {'p': 1, 'q': -3}, {'p': 12, 'q': 1}]


def solve(p, q):
    a = Fraction(9 * (p - q), 8)
    return 2 * a + 6 * (a - p)


def check(p, q):
    out = []
    for t in (0.5, 1.4, 2.2):
        # for a length of DB, AD is found from the first product; the second then settles DB
        def points(d):
            a = math.sqrt(p + d * d)
            return (a * math.cos(t), a * math.sin(t)), (d, 0.0), (-d, 0.0)

        def product(P, B, C):
            return (P[0] - B[0]) * (P[0] - C[0]) + (P[1] - B[1]) * (P[1] - C[1])
        lo, hi = 0.0, 100.0
        for _ in range(100):
            d = (lo + hi) / 2
            A, B, C = points(d)
            lo, hi = (d, hi) if product((A[0] / 3, A[1] / 3), B, C) > q else (lo, d)
        A, B, C = points(lo)
        assert abs(product(A, B, C) - p) < 1e-6
        out.append(math.dist(A, B) ** 2 + math.dist(B, C) ** 2 + math.dist(C, A) ** 2)
    return out[0] if max(out) - min(out) < 1e-6 else None
