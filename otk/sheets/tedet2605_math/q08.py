"""ข้อ 8 — 0.4 + 0.6 + 11 = 12.

``check`` computes in floating point; m is the 605."""
from math import isqrt, sqrt

PARAMS = {'m': 605}
ANSWER = 12
VARIANTS = [{'m': 720}]


def solve(m=605):
    return 1 + isqrt(m // 5)


def check(m=605):
    return round((2 * sqrt(0.2) + 12 / sqrt(80) + sqrt(m)) / sqrt(5), 9)

