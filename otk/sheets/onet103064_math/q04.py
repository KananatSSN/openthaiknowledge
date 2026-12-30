"""ข้อ 4 — a = 120 and b = 60: 180.

``check`` searches the multiples and divisors; n is the 24."""
from math import gcd, lcm

PARAMS = {'n': 24}
ANSWER = 180
VARIANTS = [{'n': 18}]


def solve(n=24):
    a = lcm(n, 30)
    return a + gcd(a, 60)


def check(n=24):
    a = next(k for k in range(1, 10 ** 4) if k % n == 0 and k % 30 == 0)
    return a + max(d for d in range(1, 61) if a % d == 0 and 60 % d == 0)

