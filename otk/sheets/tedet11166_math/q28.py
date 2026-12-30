"""ข้อ 28 — At most 84 points in the first five games.

``check`` tries the points; m is the mean to beat."""
from fractions import Fraction
from math import ceil

PARAMS = {'m': 18}
ANSWER = 29
VARIANTS = [{'m': 19}]


def solve(m=18):
    four = 23 + 14 + 11 + 20
    first = ceil(Fraction(5 * four, 4)) - 1
    return 10 * m + 1 - four - first


def check(m=18):
    last = [x for x in range(200) if any(4 * s < 5 * 68 and s + 68 + x > 10 * m for s in range(400))]
    return last[0]

