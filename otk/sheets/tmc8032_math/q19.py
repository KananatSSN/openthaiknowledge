"""ข้อ 19 — log₆ 12 + log₆ 18 = log₆ 216 = 3, so these are the roots and 144 + 324 = 468 = 13 · 36.

``check`` solves the quadratic; p is the 12, with 216/p for 18. The answer is the sum."""
from math import log, sqrt

PARAMS = {'p': 12}
ANSWER = 468
VARIANTS = [{'p': 8}]


def solve(p=12):
    return p * p + (216 // p) ** 2


def check(p=12):
    c = log(p) / log(6) * log(216 / p) / log(6)
    r = sqrt(9 - 4 * c)
    return round(36 ** ((3 + r) / 2) + 36 ** ((3 - r) / 2), 6)
