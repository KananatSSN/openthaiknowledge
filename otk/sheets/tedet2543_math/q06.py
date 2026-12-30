"""ข้อ 6 — 99! has 22 factors 5 and 29! has 6.

``check`` divides the whole product; m is the first factor 30."""
from math import prod

PARAMS = {'m': 30}
ANSWER = 16
VARIANTS = [{'m': 20}]


def solve(m=30):
    return 99 // 5 + 99 // 25 - (m - 1) // 5 - (m - 1) // 25


def check(m=30):
    v = prod(range(m, 100))
    n = 0
    while v % 5 == 0:
        v //= 5
        n += 1
    return n

