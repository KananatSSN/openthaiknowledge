"""ข้อ 29 — each maths mark is one more, so the deviations are equal and the ratio is 5/4, the means turned over.

The printed key, 25/16, is the square of this. ``check`` works both coefficients out from the data."""
from fractions import Fraction as F

PARAMS = {'up': 1}
ANSWER = F(5, 4)
VARIANTS = [{'up': 2}, {'up': 4}]


def solve(up=1):
    return F(4 + up, 4)


def check(up=1):
    def cv(d):
        m = sum(d) / len(d)
        return (sum((x - m) ** 2 for x in d) / len(d)) ** 0.5 / m
    stat = (8, 5, 4, 2, 1)
    return cv(stat) / cv([x + up for x in stat])
