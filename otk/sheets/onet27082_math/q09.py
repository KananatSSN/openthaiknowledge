"""ข้อ 9 — 1344 − 750 = 594 = 22/7 · r² · 21, so r² = 9 and r = 3.

``check`` tries the radii; v is the 750."""
from math import sqrt

PARAMS = {'v': 750}
ANSWER = 3
VARIANTS = [{'v': 1080}]


def solve(v=750):
    return sqrt((1344 - v) / 66)


def check(v=750):
    return next(k / 10 for k in range(1, 40) if abs(8 * 8 * 21 - 22 / 7 * (k / 10) ** 2 * 21 - v) < 1e-6)

