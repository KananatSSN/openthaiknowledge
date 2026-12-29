"""ข้อ 33 — the curve stays under the axis: 3c − 3 = 24.

``check`` tries quarters for c and adds the area by Simpson's rule, exact for a quadratic."""
from fractions import Fraction as F

PARAMS = {'area': 24}
ANSWER = 9
VARIANTS = [{'area': 12}, {'area': 30}]


def solve(area=24):
    return (area + 3) / 3


def check(area=24):
    for k in range(16, 200):
        def y(x, c=F(k, 4)):
            return c - x * x
        if F(3, 6) * (y(-2) + 4 * y(F(-1, 2)) + y(1)) == area:
            return F(k, 4)
