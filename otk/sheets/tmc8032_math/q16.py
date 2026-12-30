"""ข้อ 16 — A holiday is fixed by its first and last day among 16 days: C(16, 2) = 120.

``check`` lists the holidays; first is the first day of the period."""
from math import comb

PARAMS = {'first': 16}
ANSWER = 120
VARIANTS = [{'first': 20}]


def solve(first=16):
    return comb(31 - first + 1, 2)


def check(first=16):
    return sum(start + length - 1 <= 31 for length in range(2, 32 - first + 1) for start in range(first, 32))
