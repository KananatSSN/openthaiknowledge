"""ข้อ 45 — z = −1.96 gives 65 − 18.032 = 46.968, so with whole marks the lowest passing mark is 47.

``check`` inverts the normal curve for the lowest 2.5%; s is the standard deviation."""
from math import ceil, erf, sqrt

PARAMS = {'s': 9.2}
ANSWER = 47
VARIANTS = [{'s': 6}]


def solve(s=9.2):
    return ceil(65 - 1.96 * s)


def check(s=9.2):
    lo, hi = 0.0, 65.0
    for _ in range(100):
        x = (lo + hi) / 2
        share = (1 + erf((x - 65) / s / sqrt(2))) / 2
        lo, hi = (x, hi) if share < 0.025 else (lo, x)
    return next(mark for mark in range(100) if mark >= lo)
