"""ข้อ 14 — AN = 12, and tan N = 16/12 = 4/3.

``check`` tries the side AN; s is the 96."""
from math import atan2, tan

PARAMS = {'s': 96}
ANSWER = 1.3333333333333333
TOL = 1e-09
VARIANTS = [{'s': 64}]


def solve(s=96):
    return 16 * 8 / s


def check(s=96):
    an = next(k for k in range(1, 100) if 16 * k == 2 * s)
    return tan(atan2(16, an))

