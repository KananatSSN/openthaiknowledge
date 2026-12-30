"""ข้อ 24 — 31 days less 6.

``check`` tests the days; m is the month."""
from math import gcd

PARAMS = {'m': 5}
ANSWER = 25
VARIANTS = [{'m': 7}]


def solve(m=5):
    return sum(gcd(d, m) == 1 for d in range(1, 32))


def check(m=5):
    return 31 - len([d for d in range(1, 32) if any(d % k == 0 and m % k == 0 for k in range(2, 13))])

