"""ข้อ 26 — Seven copies double the size, so 35 copies give 2⁵.

``check`` enlarges step by step; n is the copy 84."""
from fractions import Fraction
from math import log2

PARAMS = {'n': 84}
ANSWER = 5
VARIANTS = [{'n': 98}]


def solve(n=84):
    return Fraction(n - 49, 7)


def check(n=84):
    size = 1.0
    for _ in range(49, n):
        size *= 2 ** (1 / 7)
    return round(log2(size), 9)

