"""ข้อ 54 — the mean is halfway, 66, so 60 is z = −2.

``check`` uses the normal curve itself."""
from math import erf, sqrt

PARAMS = {'ends': (60, 72)}
ANSWER = 2.27
TOL = 3e-3
VARIANTS = [{'ends': (59.4, 72.6)}, {'ends': (50, 62)}]


def solve(ends=(60, 72)):
    z = round((ends[1] - ends[0]) / 2 / 3, 6)
    return 50 - 100 * {2.0: 0.4773, 2.2: 0.4861}[z]


def check(ends=(60, 72)):
    lo, hi = ends
    for _ in range(100):                        # the mean that makes both tails equal
        m = (lo + hi) / 2
        left, right = 1 + erf((ends[0] - m) / 3 / sqrt(2)), 1 - erf((ends[1] - m) / 3 / sqrt(2))
        lo, hi = (m, hi) if left > right else (lo, m)
    return 50 * (1 + erf((ends[0] - lo) / 3 / sqrt(2)))
