"""ข้อ 128 — a + 1 is a common multiple of 7, 9 and 12: a = 252 − 1 = 251.

``check`` counts up; m is the first divisor."""
from math import lcm

PARAMS = {'m': 7}
ANSWER = 251
VARIANTS = [{'m': 5}]


def solve(m=7):
    return lcm(m, 9, 12) - 1


def check(m=7):
    return next(a for a in range(1, 5000) if a % m == m - 1 and a % 9 == 8 and a % 12 == 11)
