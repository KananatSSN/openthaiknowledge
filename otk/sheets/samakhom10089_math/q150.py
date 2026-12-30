"""ข้อ 150 — 0 < x/2 − 1 ≤ 10 without x/2 − 1 = 1: x in (2, 22] except 4, which has 19 integers.

``check`` tries to evaluate f at each integer; k is the 1 under the root."""
from math import log10, sqrt

PARAMS = {'k': 1}
ANSWER = 19
VARIANTS = [{'k': 2}]


def solve(k=1):
    return 2 * 10 ** k + 2 - 2 - 1


def check(k=1):
    count = 0
    for x in range(-50, 2 * 10 ** k + 50):
        try:
            v = log10(x / 2 - 1)
            1 / v + sqrt(k - v)
        except (ValueError, ZeroDivisionError):
            continue
        count += 1
    return count
