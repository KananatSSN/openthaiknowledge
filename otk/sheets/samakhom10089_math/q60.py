"""ข้อ 60 — 1/[a, b] ≤ 1/2 and so on; (1, 2, 4, 8) gives 1/2 + 1/4 + 1/8 = 7/8, the largest value.

``check`` searches all quadruples up to 24; m is the smallest value allowed for a."""
from itertools import combinations
from math import lcm

PARAMS = {'m': 1}
ANSWER = 7 / 8
VARIANTS = [{'m': 2}]


def solve(m=1):
    # doubling from m keeps every l.c.m. as small as possible
    return 7 / (8 * m)


def check(m=1):
    return max(1 / lcm(a, b) + 1 / lcm(b, c) + 1 / lcm(c, d) for a, b, c, d in combinations(range(m, 25), 4))
