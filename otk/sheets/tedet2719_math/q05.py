"""ข้อ 5 — 1/8, 3/8, 5/8, 7/8.

``check`` reduces every fraction; d is the denominator."""
from math import gcd

PARAMS = {'d': 8}
ANSWER = 4
VARIANTS = [{'d': 9}]


def solve(d=8):
    return sum(gcd(n, d) == 1 for n in range(1, d))


def check(d=8):
    return sum(all(n % p or d % p for p in range(2, d)) for n in range(1, d))

