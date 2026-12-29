"""ข้อ 47 — 2 × 0.1915 = 0.3830 is z = 1.19, and x comes before the mode: 90 − 1.19·20 = 66.2.

``check`` uses the normal curve itself."""
from math import erf, sqrt

PARAMS = {'sd': 20}                             # the boys' standard deviation
ANSWER = 66.2
VARIANTS = [{'sd': 10}]
TOL = 2e-3
_T = {0.5: 0.1915, 0.3830: 1.19}


def solve(sd=20):
    return 90 - _T[round(2 * _T[0.5], 4)] * sd


def check(sd=20):
    share = erf(0.5 / sqrt(2))
    lo, hi = 0.0, 5.0
    for _ in range(80):
        z = (lo + hi) / 2
        lo, hi = (z, hi) if erf(z / sqrt(2)) / 2 < share else (lo, z)
    return 90 - lo * sd
