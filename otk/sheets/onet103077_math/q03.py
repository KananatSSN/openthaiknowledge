"""ข้อ 3 — gcd(30, z) = 30, so z is a multiple of 30: 90.

``check`` tries the options; last is the last option."""
from math import gcd, lcm

PARAMS = {'last': 90}
ANSWER = 90
VARIANTS = [{'last': 120}]


def solve(last=90):
    return next(z for z in (5, 15, 45, last) if z % 30 == 0)


def check(last=90):
    return next(z for z in (5, 15, 45, last) if gcd(30, z) == lcm(15, 30))

