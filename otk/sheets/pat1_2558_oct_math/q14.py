"""ข้อ 14 — near 0, y = 2 + x(1 − x) has slope 1, so N is y = 2 − x, which passes through (−1, 3).

The curve is y = 2 + x|x − c|. The answer is the slope of N; at x = −1 it gives y = 3. ``check`` differentiates
numerically."""
from fractions import Fraction

PARAMS = {'c': 1}
ANSWER = -1
TOL = 1e-6
VARIANTS = [{'c': 2}, {'c': -3}, {'c': 5}]


def solve(c):
    return Fraction(-1, abs(c))


def check(c):
    y = lambda x: 2 + x * abs(x - c)
    h = 1e-4
    return -2 * h / (y(h) - y(-h))
