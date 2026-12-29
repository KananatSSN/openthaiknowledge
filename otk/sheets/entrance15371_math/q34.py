"""ข้อ 34 — 80 is z = 1, so s = 16 and 16/64.

``check`` halves for s on the normal curve."""
from math import erf, sqrt

PARAMS = {'mean': 64, 'mark': 80}
ANSWER = 25
TOL = 1e-3
VARIANTS = [{'mark': 76.8}, {'mean': 50}]


def solve(mean=64, mark=80):
    return 100 * (mark - mean) / mean


def check(mean=64, mark=80):
    lo, hi = 0.1, 100.0
    for _ in range(100):
        s = (lo + hi) / 2
        lo, hi = (s, hi) if (1 - erf((mark - mean) / s / sqrt(2))) / 2 < 0.1587 else (lo, s)
    return 100 * lo / mean
