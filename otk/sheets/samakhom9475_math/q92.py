"""ข้อ 92 — Multiplying by √(x² + 1) − x and by √(y² + 1) − y gives y = −x: the sum is 0.

``check`` solves for y numerically at several x; p is the product."""
from math import sqrt

PARAMS = {'p': 1, 'x': None}
ANSWER = 0
VARIANTS = [{'p': 4, 'x': 0}]


def solve(p=1, x=None):
    # x = 0: y + √(y² + 1) = p gives y = (p − 1/p)/2
    return 0 if p == 1 else (p - 1 / p) / 2


def check(p=1, x=None):
    sums = []
    for t in ((-2.0, -0.3, 0.0, 1.0, 5.0) if x is None else (x,)):
        lo, hi = -100.0, 100.0
        for _ in range(200):
            y = (lo + hi) / 2
            lo, hi = (y, hi) if (t + sqrt(t * t + 1)) * (y + sqrt(y * y + 1)) < p else (lo, y)
        sums.append(t + lo)
    assert max(sums) - min(sums) < 1e-6
    return round(sums[0], 6)
