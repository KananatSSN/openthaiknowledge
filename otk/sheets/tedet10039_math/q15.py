"""ข้อ 15 — 5 and 2.

``check`` tries pairs; b is the 45."""
from math import gcd

PARAMS = {'b': 45}
ANSWER = 7
VARIANTS = [{'b': 30}]


def solve(b=45):
    g = gcd(18, b)
    return b // g + 18 // g


def check(b=45):
    return min(x + y for x in range(1, 60) for y in range(1, 60) if 18 * x == b * y)

