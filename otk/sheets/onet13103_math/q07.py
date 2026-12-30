"""ข้อ 7 — 5000/35 = 142.9, so 143 jumps.

``check`` jumps one by one; m is the 50."""
from math import ceil

PARAMS = {'m': 50}
ANSWER = 143
VARIANTS = [{'m': 20}]


def solve(m=50):
    return ceil(100 * m / 35)


def check(m=50):
    way, n = 0, 0
    while way < 100 * m:
        way, n = way + 35, n + 1
    return n

