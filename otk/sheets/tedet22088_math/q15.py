"""ข้อ 15 — 24 · 240 ÷ 48.

``check`` tries the number; n is the given number."""
from math import gcd

PARAMS = {'n': 48}
ANSWER = 120
VARIANTS = [{'n': 24}]


def solve(n=48):
    return 24 * 240 // n


def check(n=48):
    return next(x for x in range(1, 241) if gcd(x, n) == 24 and x * n // gcd(x, n) == 240)

