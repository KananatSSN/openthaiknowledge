"""ข้อ 15 — A multiple of 60.

``check`` looks at the divisors; g is the second greatest common divisor."""
from math import gcd

PARAMS = {'g': 20}
ANSWER = 60
VARIANTS = [{'g': 8}]


def solve(g=20):
    return next(a for a in range(1, 2000) if gcd(36, a) == 12 and gcd(40, a) == g)


def check(g=20):
    common = lambda m, a: max(d for d in range(1, m + 1) if m % d == 0 and a % d == 0)
    return next(a for a in range(12, 2000, 12) if a % g == 0 and common(36, a) == 12 and common(40, a) == g)

