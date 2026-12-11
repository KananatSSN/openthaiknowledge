"""ข้อ 14 — 2^(−x) · 2^(2x² + 2x) = 2³ gives 2x² + x − 3 = 0; both roots are real, sum −1/2.

The answer is the sum of the roots of (1/2)ˣ · 4^(px² + qx) = 2ᵉ, i.e. 2px² + (2q − 1)x − e = 0. ``check``
scans for sign changes in logarithms."""

import math
from fractions import Fraction

PARAMS = {'p': 1, 'q': 1, 'e': 3}
ANSWER = Fraction(-1, 2)
TOL = 1e-8
VARIANTS = [{'q': 2, 'e': 1}, {'p': 2, 'q': -1, 'e': 10}, {'p': 1, 'q': 0, 'e': 6}]


def solve(p=1, q=1, e=3):
    A, B, C = 2 * p, 2 * q - 1, -e
    assert B * B - 4 * A * C > 0
    return Fraction(-B, A)


def check(p=1, q=1, e=3):
    g = lambda x: -x * math.log(2) + (p * x * x + q * x) * math.log(4) - e * math.log(2)
    roots, x, step = [], -30.0 + 1e-6, 0.0007
    while x < 30:
        if g(x) * g(x + step) < 0:
            lo, hi = x, x + step
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if g(lo) * g(mid) <= 0 else (mid, hi)
            roots.append(lo)
        x += step
    return sum(roots)
