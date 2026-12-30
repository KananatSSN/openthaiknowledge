"""ข้อ 14 — The fewer units, the longer the unit. The answer is the option number.

``check`` divides a table of a fixed length; c lists the counts."""
from fractions import Fraction

PARAMS = {'c': (3, 4, 5, 7, 10)}
ANSWER = 1
VARIANTS = [{'c': (6, 4, 5, 7, 10)}]


def solve(c=(3, 4, 5, 7, 10)):
    return c.index(min(c)) + 1


def check(c=(3, 4, 5, 7, 10)):
    unit = [Fraction(1, k) for k in c]
    return unit.index(max(unit)) + 1

