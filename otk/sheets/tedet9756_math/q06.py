"""ข้อ 6 — xy is 12, 25 or 36.

``check`` tests the 36 pairs; n is the 61."""
from math import sqrt

PARAMS = {'n': 61}
ANSWER = 6
VARIANTS = [{'n': 40}]


def solve(n=61):
    count = 0
    for s in range(1, 10):
        p = n - s * s
        count += sum(1 for x in range(1, 7) if p > 0 and p % x == 0 and p // x <= 6)
    return count


def check(n=61):
    return sum(n > x * y and sqrt(n - x * y) == int(sqrt(n - x * y)) for x in range(1, 7) for y in range(1, 7))

