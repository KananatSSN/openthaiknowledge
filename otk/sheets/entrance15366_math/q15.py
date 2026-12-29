"""ข้อ 15 — g(f(x)) = 1/√(5 + x²) with 0 ≤ x² ≤ 4, so the values run from 1/3 to 1/√5.

``check`` looks for an x that gives each option."""
from math import sqrt

PARAMS = {'c': 9}
ANSWER = '3'
VARIANTS = [{'c': 6}, {'c': 15}]
_D = (2, 4, 8, 14)


def solve(c=9):
    return ', '.join(str(i) for i, d in enumerate(_D, 1) if c - 4 <= d <= c) or 'ไม่มี'


def check(c=9):
    def gf(x):
        return 1 / sqrt(c - (4 - x * x))
    out = []
    for i, d in enumerate(_D, 1):
        lo, hi = 0.0, 2.0
        if gf(hi) <= 1 / sqrt(d) <= gf(lo):
            for _ in range(100):
                x = (lo + hi) / 2
                lo, hi = (x, hi) if gf(x) > 1 / sqrt(d) else (lo, x)
            if abs(gf(lo) - 1 / sqrt(d)) < 1e-9:
                out.append(str(i))
    return ', '.join(out) or 'ไม่มี'
