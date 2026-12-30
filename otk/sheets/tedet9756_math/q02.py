"""ข้อ 2 — BC = 12, and D lies 9 km lower than A.

``check`` tries whole distances; d is CD = 4 km."""
from math import isqrt

PARAMS = {'d': 4}
ANSWER = 15
VARIANTS = [{'d': 11}]


def solve(d=4):
    return isqrt(13 * 13 - 25 + (5 + d) ** 2)


def check(d=4):
    BC = next(x for x in range(1, 13) if x * x + 25 == 169)
    return round(abs(complex(0, 5) - complex(BC, -d)), 9)

