"""ข้อ 4 — n² − 2n = 48.

``check`` tries the numbers; d is the 48."""
from math import isqrt

PARAMS = {'d': 48}
ANSWER = 8
VARIANTS = [{'d': 80}]


def solve(d=48):
    return 1 + isqrt(d + 1)


def check(d=48):
    return next(n for n in range(1, 1000) if n * n - 2 * n == d)

