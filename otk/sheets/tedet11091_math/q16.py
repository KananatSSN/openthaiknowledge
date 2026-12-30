"""ข้อ 16 — 10/25.

``check`` tries the denominators; p is the product."""
from math import isqrt

PARAMS = {'p': 250}
ANSWER = 10
VARIANTS = [{'p': 360}]


def solve(p=250):
    k = isqrt(p // 10)
    return 2 * k


def check(p=250):
    return next(a for a in range(1, p) if p % a == 0 and 5 * a == 2 * (p // a))

