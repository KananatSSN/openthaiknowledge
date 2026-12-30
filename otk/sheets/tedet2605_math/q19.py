"""ข้อ 19 — 3(x − y)² + √5(x − y) = 15 + 5.

``check`` uses concrete numbers; k is the 3 (and the 6 is 2k)."""
from math import sqrt

PARAMS = {'k': 3}
ANSWER = 20
VARIANTS = [{'k': 4}]


def solve(k=3):
    return 5 * k + 5


def check(k=3):
    r = sqrt(5)
    y = 1.75
    x = y + r
    return round(k * x * x + r * x + k * y * y - r * y - 2 * k * x * y, 9)

