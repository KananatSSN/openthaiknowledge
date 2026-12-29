"""ข้อ 31 — 8 + 4b + 2c = 2(1 + b + c) gives b = −3, so the slope 6x − 6 is zero at x = 1.

``check`` tries b, with the constant anywhere."""
from fractions import Fraction as F

PARAMS = {'end': 2}                             # area to x = end is end times the area to x = 1
ANSWER = 1
VARIANTS = [{'end': 5}, {'end': 3}]


def solve(end=2):
    return F(end + 1, 3)


def check(end=2):
    def area(b, c, x):
        def y(t):
            return 3 * t * t + 2 * b * t + c
        return F(x, 6) * (y(0) + 4 * y(F(x, 2)) + y(x))
    b, = [F(j, 2) for j in range(-80, 81) if all(area(F(j, 2), c, end) == end * area(F(j, 2), c, 1) for c in (0, 30))]
    return next(F(i, 12) for i in range(-60, 61) if 6 * F(i, 12) + 2 * b == 0)
