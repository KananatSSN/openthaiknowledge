"""ข้อ 2 — (−9 + 23)/2.

``check`` walks from both ends to the middle; b is the point 23."""
from fractions import Fraction

PARAMS = {'b': 23}
ANSWER = 7
VARIANTS = [{'b': 27}]


def solve(b=23):
    return Fraction(-9 + b, 2)


def check(b=23):
    a, c = -9, b
    while a < c:
        a, c = a + 1, c - 1
    return a if a == c else None

