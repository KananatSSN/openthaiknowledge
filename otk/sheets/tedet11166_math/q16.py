"""ข้อ 16 — 32 and 33.

``check`` tries the pages; n is the product."""
from math import isqrt

PARAMS = {'n': 1056}
ANSWER = 65
VARIANTS = [{'n': 1190}]


def solve(n=1056):
    return isqrt(4 * n + 1)


def check(n=1056):
    return next(2 * a + 1 for a in range(1, n) if a * (a + 1) == n)

