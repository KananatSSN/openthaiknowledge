"""ข้อ 32 — each number is at most 1278; with x = 1279 − x′ and so on, x′ + y′ + z′ = 1280 has C(1279, 2) = 817,281 solutions.

``n`` is the 2557. ``check`` counts y for every x."""
from math import comb

PARAMS = {'n': 2557}
ANSWER = 817281
VARIANTS = [{'n': 9}, {'n': 10}, {'n': 301}]


def solve(n):
    top = n // 2
    return comb(n - 1, 2) - 3 * comb(n - 1 - top, 2)


def check(n):
    count = 0
    for x in range(1, n):
        if 2 * x <= n:
            # y and z = n − x − y are both from 1 to n/2
            low, high = max(1, n - x - n // 2), min(n // 2, n - x - 1)
            count += max(0, high - low + 1)
    return count
