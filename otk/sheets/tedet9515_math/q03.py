"""ข้อ 3 — x = −3 ± √11 lies near −6.3 and 0.3.

``check`` tests the integers; c is the 3."""
from math import isqrt

PARAMS = {'c': 3}
ANSWER = 7
VARIANTS = [{'c': 9}]


def solve(c=3):
    r = isqrt(9 + c - 2)                      # the root for c = 3 is no whole number
    return 2 * r + 1


def check(c=3):
    return sum(x * x + 4 * x - c < -2 * x - 1 for x in range(-60, 61))

