"""ข้อ 8 — 7 · 13 = 91, so the perimeter is 2 · 20 = 40.

``check`` solves the equation with the root formula; s is the 91."""
from math import sqrt

PARAMS = {'s': 91}
ANSWER = 40
VARIANTS = [{'s': 160}]


def solve(s=91):
    x = next(k for k in range(1, 100) if k * (k + 6) == s)
    return 2 * (2 * x + 6)


def check(s=91):
    return 4 * sqrt(9 + s)

