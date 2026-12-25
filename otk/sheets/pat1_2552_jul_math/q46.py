"""ข้อ 46 — n(n + 1)/2 = n! only for n = 1 and 3, so the largest difference is 3 − 1 = 2.

In general the product is ``k`` times the sum. ``check`` tries n."""
from math import factorial, prod

PARAMS = {'k': 1}
ANSWER = 2
VARIANTS = [{'k': 8}, {'k': 180}, {'k': 8064}]


def solve(k):
    # 2(n − 1)! = k(n + 1)
    return max(n for n in range(1, 30) if 2 * factorial(n - 1) == k * (n + 1)) - 1


def check(k):
    best = None
    for n in range(1, 30):
        v = range(1, n + 1)
        if prod(v) == k * sum(v):
            best = max(v) - min(v)
    return best
