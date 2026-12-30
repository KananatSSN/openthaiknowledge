"""ข้อ 14 — 60 + 3 · 30√3 ≈ 60 + 155.7 = 215.7.

``check`` stacks the logs with Pythagoras; n is the number of rows."""
from math import sqrt

PARAMS = {'n': 4}
ANSWER = 216
VARIANTS = [{'n': 5}]


def solve(n=4):
    return round(60 + (n - 1) * 30 * 1.73)


def check(n=4):
    y = 30.0
    for _ in range(n - 1):
        y += sqrt(60 ** 2 - 30 ** 2)
    return round(y + 30)

