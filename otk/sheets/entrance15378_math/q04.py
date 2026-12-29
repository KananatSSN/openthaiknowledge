"""ข้อ 4 — det A = 10, so det B/100 = 1/100: (x + 1)(3 − x) − 2 = 1 gives x = 0 or 2.

``check`` tries quarters of whole numbers."""
from fractions import Fraction as F

PARAMS = {'A': (1, 3, -2, 4), 'k': 10}
ANSWER = 2
VARIANTS = [{'k': 5}, {'A': (1, 3, -1, 2)}]


def solve(A=(1, 3, -2, 4), k=10):
    # x² − 2x + (need − 1) = 0 has roots adding to 2 when it has two different roots
    need = F(k * k, (A[0] * A[3] - A[1] * A[2]) ** 2)
    return 2 if need < 2 else 0 if need > 2 else 1


def check(A=(1, 3, -2, 4), k=10):
    det = A[0] * A[3] - A[1] * A[2]
    target = F(1, det * det)

    def gap(x):
        return ((x + 1) * (3 - x) - 2) / (k * k) - float(target)
    total, x, step = 0, -20.0013, 0.0077
    while x < 20:
        if gap(x) * gap(x + step) < 0:
            lo, hi = x, x + step
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if gap(lo) * gap(mid) > 0 else (lo, mid)
            total += lo
        x += step
    return round(total, 9)
