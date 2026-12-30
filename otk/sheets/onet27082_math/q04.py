"""ข้อ 4 — y = 4 − x² has the height 3 at x = ±1, so the bar is 2 long.

``check`` goes along the parabola; h is the 3."""
from math import sqrt

PARAMS = {'h': 3}
ANSWER = 2
VARIANTS = [{'h': 1.75}]


def solve(h=3):
    return 2 * sqrt(4 - h)


def check(h=3):
    return next(2 * k / 1000 for k in range(2001) if 4 - (k / 1000) ** 2 <= h)

