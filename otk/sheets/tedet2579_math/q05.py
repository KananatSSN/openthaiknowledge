"""ข้อ 5 — 14 − 8 = 6 of 30.

``check`` makes the table of the groups; c lists the values of the graph."""
from fractions import Fraction

PARAMS = {'c': (3, 8, 14, 23, 28, 30)}
ANSWER = 20
VARIANTS = [{'c': (4, 10, 19, 23, 28, 30)}]


def solve(c=(3, 8, 14, 23, 28, 30)):
    return Fraction(100 * (c[2] - c[1]), c[-1])


def check(c=(3, 8, 14, 23, 28, 30)):
    groups = [b - a for a, b in zip((0, *c), c)]
    return 100 * groups[2] / sum(groups)

