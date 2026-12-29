"""ข้อ 8 — 80 is one standard deviation above 65, so the English mark is 59 + 10.

``check`` tries whole marks."""
from fractions import Fraction as F

PARAMS = {'x': 80, 'thai': (65, 15), 'eng': (59, 10)}
ANSWER = 69
VARIANTS = [{'x': 50}, {'thai': (68, 12), 'eng': (55, 15)}]


def solve(x=80, thai=(65, 15), eng=(59, 10)):
    return eng[0] + F(x - thai[0], thai[1]) * eng[1]


def check(x=80, thai=(65, 15), eng=(59, 10)):
    return next(y for y in range(0, 101) if (y - eng[0]) * thai[1] == (x - thai[0]) * eng[1])
