"""ข้อ 37 — 33 multiples of 3 less 4 multiples of 21, on both sides of 0.

``check`` tests every number."""
from math import gcd

PARAMS = {'g': 3}
ANSWER = 58
VARIANTS = [{'g': 7}, {'g': 21}]


def solve(g=3):
    return 2 * (100 // g - (100 // 21 if g < 21 else 0))


def check(g=3):
    return sum(gcd(x, 21) == g for x in range(-100, 101) if x)
