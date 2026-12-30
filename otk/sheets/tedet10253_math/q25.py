"""ข้อ 25 — 63 is too small: 123, 183, …, 963.

``check`` tests every number; d is the second divisor."""
from math import lcm

PARAMS = {'d': 15}
ANSWER = 15
VARIANTS = [{'d': 18}]


def solve(d=15):
    m = lcm(12, d)
    return (999 - 3) // m - (99 - 3) // m


def check(d=15):
    return sum(n % 12 == 3 and n % d == 3 for n in range(100, 1000))

