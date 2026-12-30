"""ข้อ 17 — AB = 20 = CD, so QC = √300 ≈ 17.

``check`` tries the distances; p is the 16."""
from math import sqrt

PARAMS = {'p': 16}
ANSWER = 17
VARIANTS = [{'p': 14}]


def solve(p=16):
    return round(sqrt(144 + p * p - 100))


def check(p=16):
    return min(range(1, 100), key=lambda x: abs(x * x + 100 - 144 - p * p))

