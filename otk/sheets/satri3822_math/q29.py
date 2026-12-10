"""ข้อ 29 — 16 times the area means 4 times the side, so 4 times the perimeter.

The answer is the factor. ``check`` tries a side of 1."""

PARAMS = {'k': 16}
ANSWER = 4
VARIANTS = [{'k': 9}, {'k': 25}, {'k': 64}]


def solve(k=16):
    import math
    return math.isqrt(k)


def check(k=16):
    s = next(s for s in range(1, 100) if s * s == k)
    return 4 * s // 4
