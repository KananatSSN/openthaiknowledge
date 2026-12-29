"""ข้อ 48 — y = (x + 1)² − 4 stays below the axis: 8 − 8/3.

``check`` finds b and c in whole numbers and adds strips."""
from fractions import Fraction as F

PARAMS = {'low': -4}
ANSWER = F(16, 3)
VARIANTS = [{'low': -5}, {'low': -7}]


def solve(low=-4):
    return -2 * low - F(8, 3)


def check(low=-4):
    b, c = next((b, c) for b in range(-9, 10) for c in range(-20, 21)
                if 1 - b + c == low and all(x * x + b * x + c > low for x in (-2, 0, -1.5, -0.5)))
    n, s = 8, F(0)
    for i in range(2 * n):                      # Simpson's rule, exact for a quadratic
        a, e = -1 + F(i, n), -1 + F(i + 1, n)
        v = [abs(x * x + b * x + c) for x in (a, (a + e) / 2, e)]
        s += (v[0] + 4 * v[1] + v[2]) / (6 * n)
    return s
