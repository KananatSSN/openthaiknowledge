"""ข้อ 21 — AB = 4 and CD = 8: 4 + q = 16.

``check`` tries the distances; m is the factor 2."""
from math import sqrt

PARAMS = {'m': 2}
ANSWER = 12
VARIANTS = [{'m': 3}]


def solve(m=2):
    return 4 * m * m - 4


def check(m=2):
    def width(c):
        return sqrt(36 - 4 * c)
    return next(k for k in range(1, 500) if abs(width(5 - k) - m * width(5)) < 1e-9)

