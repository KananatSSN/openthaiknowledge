"""ข้อ 20 — (100 + x)(400 − x) = 45600 gives x = 20.

``check`` tries the percents; g is the 14."""
from math import sqrt

PARAMS = {'g': 14}
ANSWER = 20
VARIANTS = [{'g': 26}]


def solve(g=14):
    return 150 - sqrt(150 ** 2 - 400 * g)


def check(g=14):
    return next(x for x in range(1, 50) if (100 + x) * (400 - x) == 400 * (100 + g))

