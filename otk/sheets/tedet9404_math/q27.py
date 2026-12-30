"""ข้อ 27 — Three quarters of the area, three times.

``check`` counts the small triangles with odd numbers in Pascal's triangle; a is the area."""
from fractions import Fraction
from math import comb

PARAMS = {'a': 128}
ANSWER = 54
VARIANTS = [{'a': 192}]


def solve(a=128):
    return a * Fraction(3, 4) ** 3


def check(a=128):
    odd = sum(comb(r, k) % 2 for r in range(8) for k in range(r + 1))
    return a * odd / 64

