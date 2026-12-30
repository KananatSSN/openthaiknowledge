"""ข้อ 3 — 21 mm a year for 15 years.

``check`` adds the years; n is the 15."""
from math import isqrt

PARAMS = {'n': 15}
ANSWER = 315
VARIANTS = [{'n': 20}]


def solve(n=15):
    return isqrt(441) * n


def check(n=15):
    rise = next(k for k in range(100) if k * k == 441)
    return sum(rise for _ in range(n))

