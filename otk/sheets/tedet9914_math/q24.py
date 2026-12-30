"""ข้อ 24 — a² − a = 3 and b² + b = 2: 6.

``check`` computes the nested roots; m is the 3."""
from math import sqrt

PARAMS = {'m': 3}
ANSWER = 6
VARIANTS = [{'m': 5}]


def solve(m=3):
    return m * 2


def check(m=3):
    a = b = 1.0
    for _ in range(200):
        a, b = sqrt(m + a), sqrt(2 - b)
    return round(a * b * (a - 1) * (b + 1), 6)

