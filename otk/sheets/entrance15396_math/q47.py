"""ข้อ 47 — ŷ = 8/3 − 2(x − 1), and at x = 1/3 it is 8/3 + 4/3.

``check`` solves the normal equations."""
from fractions import Fraction as F

PARAMS = {'num': 1}                             # x = num/3
ANSWER = 4
VARIANTS = [{'num': 6}]


def solve(num=1):
    return 8 / 3 - 2 * (num / 3 - 1)


def check(num=1):
    X, Y = (0, 1, 2), (5, 2, 1)
    sx, sy, sxx, sxy = sum(X), sum(Y), sum(x * x for x in X), sum(x * y for x, y in zip(X, Y))
    d = 3 * sxx - sx * sx
    a, b = F(sy * sxx - sx * sxy, d), F(3 * sxy - sx * sy, d)
    return float(a + b * F(num, 3))
