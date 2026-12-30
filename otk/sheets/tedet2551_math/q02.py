"""ข้อ 2 — 18 + 180.

``check`` lists divisors and multiples; b is the 90."""
from math import gcd

PARAMS = {'b': 90}
ANSWER = 198
VARIANTS = [{'b': 60}]


def solve(b=90):
    g = gcd(36, b)
    return g + 36 * b // g


def check(b=90):
    return max(d for d in range(1, 37) if 36 % d == 0 and b % d == 0) + next(m for m in range(b, 36 * b + 1, b) if m % 36 == 0)

