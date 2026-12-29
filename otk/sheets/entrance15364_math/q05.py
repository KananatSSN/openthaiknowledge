"""ข้อ 5 — 2 + b³ + b = 12, so b = 2.

``check`` tries b and adds the area with Simpson's rule."""
from fractions import Fraction as F

PARAMS = {'left': 2, 'total': 12}
ANSWER = 2
VARIANTS = [{'total': 32}, {'left': 3, 'total': 5}]


def solve(left=2, total=12):
    return next(b for b in range(0, 100) if b ** 3 + b == total - left)


def check(left=2, total=12):
    for i in range(0, 41):
        b = F(i, 4)
        if left + b / 6 * (1 + 4 * (3 * b * b / 4 + 1) + 3 * b * b + 1) == total:
            return b
