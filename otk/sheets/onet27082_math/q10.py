"""ข้อ 10 — With the base s the slant height is s√5/2 and the four faces are s²√5, so s = 5 and the pipe has 2.5.

``check`` tries the bases; k is the 25."""
from math import hypot, sqrt

PARAMS = {'k': 25}
ANSWER = 2.5
VARIANTS = [{'k': 9}]


def solve(k=25):
    return sqrt(k) / 2


def check(k=25):
    return next(s / 20 for s in range(1, 200) if abs(4 * (s / 10) * hypot(s / 10, s / 20) / 2 - k * sqrt(5)) < 1e-9)

