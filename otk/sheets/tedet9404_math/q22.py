"""ข้อ 22 — 60 less 12.

``check`` sieves the multiples of 3 and 11; m is the 19."""
from math import gcd

PARAMS = {'m': 19}
ANSWER = 48
VARIANTS = [{'m': 30}]


def solve(m=19):
    return sum(gcd(k, 99) == 1 for k in range(m + 1, 99))


def check(m=19):
    f = lambda n: n - n // 3 - n // 11 + n // 33
    return f(98) - f(m)

