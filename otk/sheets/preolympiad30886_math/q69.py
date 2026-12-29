"""ข้อ 69 — 132 = 11·12 and 55 = 11·5, so AB = 11·13 = 143.

``check`` searches whole lengths."""
import math

PARAMS = {'a': 132, 'b': 55}
ANSWER = 143
VARIANTS = [{'a': 48}, {'a': 60, 'b': 63}, {'a': 80, 'b': 39}]


def solve(a=132, b=55):
    return math.hypot(a, b)


def check(a=132, b=55):
    return next(c for c in range(1, 1000) if (c - a) * (c + a) == b * b)
