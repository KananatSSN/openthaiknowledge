"""ข้อ 30 — A = [−2011, −25) ∪ {1} and B = [−54, 52], so C = {−54, …, −26, 1} with sum 1160 + 1 = 1161.

``check`` tests every whole number; k is the 67."""
from math import sqrt

PARAMS = {'k': 67}
ANSWER = 1161
VARIANTS = [{'k': 50}]


def solve(k=67):
    r = k - 14                                         # |x + 1| ≤ r
    return sum(range(26, r + 2)) + 1


def check(k=67):
    total = 0
    for x in range(-2011, 2):
        if x == -25:
            continue
        root = sqrt(2011 - 2010 * x - x * x)
        nested = abs(x + 1)
        for n in (2, 3, 4, 5):
            nested = abs(nested + n)
        if root / (25 + x) <= root / (54 - x) and nested <= k:
            total += abs(x)
    return total
