"""ข้อ 37 — 33% lie below, so z = −0.44: 80 − 6.6.

``check`` finds the point on the normal curve."""
from math import erf, sqrt

PARAMS = {'s': 15}
ANSWER = 73.4
TOL = 1e-3
VARIANTS = [{'s': 10}, {'s': 5}]


def solve(s=15):
    return 80 - 0.44 * s


def check(s=15):
    lo, hi = 0.0, 80.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if (1 + erf((x - 80) / s / sqrt(2))) / 2 < 0.33 else (lo, x)
    return lo
