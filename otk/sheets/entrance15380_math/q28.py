"""ข้อ 28 — x² − 3x − 3 = 1 at x = 4 (x = −1 is not in quadrant 4), y = −15, and a 45° line needs 15√2 to climb 15.

``check`` scans the curve for the point and follows the tangent."""
from fractions import Fraction as F
from math import hypot

PARAMS = {'c': F(1, 3)}
ANSWER = 21.213203435596427
VARIANTS = [{'c': F(4, 3)}, {'c': F(-2, 3)}]


def solve(c=F(1, 3)):
    y = F(64, 3) - 24 - 12 - c
    return abs(float(y)) * 2 ** 0.5


def check(c=F(1, 3)):
    def y(x):
        return x ** 3 / 3 - 3 * x * x / 2 - 3 * x - c

    def slope(x):
        h = F(1, 100)
        return (y(x + h) - y(x - h)) / (2 * h) - h * h / 3      # exact for a cubic
    (x, m), = [(F(k, 4), slope(F(k, 4))) for k in range(1, 80) if abs(slope(F(k, 4))) == 1 and y(F(k, 4)) < 0]
    foot = x - y(x) / m
    return hypot(float(foot - x), float(y(x)))
