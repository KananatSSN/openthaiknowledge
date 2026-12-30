"""ข้อ 25 — The sum is 9 and the product 18: 6 and 3.

``check`` tries the numbers; p is the 2."""
from math import sqrt

PARAMS = {'p': 2}
ANSWER = 3
VARIANTS = [{'p': 0}]


def solve(p=2):
    return sqrt(81 - 36 * p)


def check(p=2):
    return next(abs(x - (9 - x)) for x in range(10) if x * (9 - x) == 9 * p)

