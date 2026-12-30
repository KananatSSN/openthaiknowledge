"""ข้อ 12 — Three quarters of an hour.

``check`` compares in minutes; f lists the parts of an hour."""
from fractions import Fraction

PARAMS = {'f': [[3, 5], [3, 4], [1, 5]]}
ANSWER = 45
VARIANTS = [{'f': [[3, 5], [1, 4], [1, 5]]}]


def solve(f=[[3, 5], [3, 4], [1, 5]]):
    return 60 * max(Fraction(a, b) for a, b in f)


def check(f=[[3, 5], [3, 4], [1, 5]]):
    return max(60 // b * a for a, b in f)

