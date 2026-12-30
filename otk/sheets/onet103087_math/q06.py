"""ข้อ 6 — 4 + 24 = 28.

``check`` searches the divisors and multiples; b is the 12."""
from math import gcd

PARAMS = {'b': 12}
ANSWER = 28
VARIANTS = [{'b': 20}]


def solve(b=12):
    return gcd(8, b) + 8 * b // gcd(8, b)


def check(b=12):
    low = max(d for d in range(1, 9) if 8 % d == 0 and b % d == 0)
    high = next(m for m in range(1, 8 * b + 1) if m % 8 == 0 and m % b == 0)
    return low + high

