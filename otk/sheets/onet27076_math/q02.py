"""ข้อ 2 — (2x + 4)² has the middle term 16x.

``check`` tries k from 0 until the two roots agree; c is the 16."""
from math import isqrt

PARAMS = {'c': 16}
ANSWER = 16
VARIANTS = [{'c': 25}]


def solve(c=16):
    return 2 * 2 * isqrt(c)


def check(c=16):
    return next(k for k in range(200) if k * k - 4 * 4 * c == 0)

