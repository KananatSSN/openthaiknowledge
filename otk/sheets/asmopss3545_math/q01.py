"""ข้อ 1 — Squaring √(x + 4√(3(x − 1))) = 2 + √x leaves √(3(x − 1)) = 1 + √x, so 3(√x − 1) = √x + 1 and √x = 2.

``check`` bisects the printed equation."""
from math import sqrt

PARAMS = {'m': 3}                               # m(x − 1) under the inner root
ANSWER = 4
VARIANTS = [{'m': 2}]


def solve(m=3):
    return ((m + 1) / (m - 1)) ** 2


def check(m=3):
    lo, hi = 1.0, 1000.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 1 + sqrt(x + 4 * sqrt(m * (x - 1))) < 3 + sqrt(x) else (lo, x)
    return lo
