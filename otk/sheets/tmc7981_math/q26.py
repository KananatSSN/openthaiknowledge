"""ข้อ 26 — k occurs 2k + 1 times for k ≤ 43 and 44 occurs 85 times; adding the factors 2 gives 1973.

``check`` counts the factors 2 of every term; last is 2020."""
from math import isqrt

PARAMS = {'last': 2020}
ANSWER = 1973
VARIANTS = [{'last': 1000}]


def solve(last=2020):
    # multiples of 2, 4, 8, … among the terms
    total, p, top = 0, 2, isqrt(last)
    while p <= top:
        for k in range(p, top + 1, p):
            total += min(last, k * k + 2 * k) - k * k + 1
        p *= 2
    return total


def check(last=2020):
    total, r = 0, 1
    for n in range(1, last + 1):
        if (r + 1) * (r + 1) <= n:
            r += 1
        v = r
        while v % 2 == 0:
            v //= 2
            total += 1
    return total
