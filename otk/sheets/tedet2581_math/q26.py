"""ข้อ 26 — The roots 3 and 7 are 4 apart; 8 apart needs the lowest value −16 in place of −4.

``check`` tries the shifts; k is the factor 2."""
from math import sqrt

PARAMS = {'k': 2}
ANSWER = 12
VARIANTS = [{'k': 3}]


def solve(k=2):
    return 4 * k * k - 4


def check(k=2):
    def width(c):
        return sqrt(100 - 4 * c)
    return next(s for s in range(500) if abs(width(21 - s) - k * width(21)) < 1e-9)

