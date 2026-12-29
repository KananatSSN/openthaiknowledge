"""ข้อ 2 — 3x + 4 > 10(x − 1) gives x < 2, and x > 1 for the logarithm.

``check`` finds the end by halving."""
from math import log10

PARAMS = {'c': 4}
ANSWER = 3
VARIANTS = [{'c': 11}, {'c': 18}]


def solve(c=4):
    return 1 + (c + 10) / 7


def check(c=4):
    lo, hi = 1 + 1e-12, 100.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if log10(3 * x + c) > log10(x - 1) + 1 else (lo, x)
    return round(1 + lo, 9)
