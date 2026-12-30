"""ข้อ 30 — A = [−2011, −25) ∪ {1} and B = (−79, −25], so C = {−78, …, −26} with sum 53 · 52 = 2756.

``check`` tests every whole number; k is the 4 in the logarithm."""
from math import log, sqrt

PARAMS = {'k': 4}
ANSWER = 2756
VARIANTS = [{'k': 5}]


def solve(k=4):
    # 3^(k−1) ≤ 2 − x < 3^k, together with x < −25
    first, last = max(26, 3 ** (k - 1) - 2), 3 ** k - 3
    return (last - first + 1) * (first + last) // 2


def check(k=4):
    total = 0
    for x in range(-2011, 2):
        if x == -25:
            continue
        root = sqrt(2011 - 2010 * x - x * x)
        if root / (25 + x) > root / (54 - x):
            continue
        inner = k - log(2 - x) / log(3) if x < 2 else -1
        if 1e-9 < inner <= 1 + 1e-9:
            total += abs(x)
    return total
