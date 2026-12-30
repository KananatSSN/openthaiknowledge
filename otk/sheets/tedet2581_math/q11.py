"""ข้อ 11 — d² = 4(30 − d) − 3.

``check`` tries the days; c is the 3."""
from math import isqrt

PARAMS = {'c': 3}
ANSWER = 9
VARIANTS = [{'c': 24}]


def solve(c=3):
    return isqrt(4 + 120 - c) - 2


def check(c=3):
    return next(d for d in range(31) if d * d + c == 4 * (30 - d))

