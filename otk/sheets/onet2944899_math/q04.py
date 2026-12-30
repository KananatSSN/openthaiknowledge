"""ข้อ 4 — a = 12, and the smallest number divisible by 5 and 12 is 60.

``check`` tries the numbers; m is the 60."""
from math import gcd, lcm

PARAMS = {'m': 60}
ANSWER = 60
VARIANTS = [{'m': 54}]


def solve(m=60):
    return lcm(5, gcd(36, m))


def check(m=60):
    a = max(d for d in range(1, 37) if 36 % d == 0 and m % d == 0)
    return next(n for n in range(1, 1000) if n % 5 == 0 and n % a == 0)

