"""ข้อ 4 — gcd(8, 12) = 4.

``check`` tries the box sizes; m is the number of mangoes."""
from math import gcd

PARAMS = {'m': 8}
ANSWER = 4
VARIANTS = [{'m': 18}]


def solve(m=8):
    return gcd(m, 12)


def check(m=8):
    return max(k for k in range(1, 13) if m % k == 0 and 12 % k == 0)

