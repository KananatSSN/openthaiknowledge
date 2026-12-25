"""ข้อ 34 — y(1) = 1 and y′(1) = 6 + ½ = 13/2, so the normal has the slope −2/13: 2x + 13y − 15 = 0.

2 is ``c``. The answer is (slope, y-intercept). ``check`` takes the derivative numerically."""
import math
from fractions import Fraction

PARAMS = {'c': 2}
ANSWER = (Fraction(-2, 13), Fraction(15, 13))
TOL = 1e-6
VARIANTS = [{'c': 1}, {'c': 5}, {'c': -1}]


def solve(c):
    m = -1 / (3 * c + Fraction(1, 2))
    return m, c - 1 - m


def check(c):
    f = lambda x: c * x ** 3 - 1 / math.sqrt(x)
    h = 1e-3
    s = (8 * (f(1 + h) - f(1 - h)) - (f(1 + 2 * h) - f(1 - 2 * h))) / (12 * h)
    return -1 / s, f(1) + 1 / s
