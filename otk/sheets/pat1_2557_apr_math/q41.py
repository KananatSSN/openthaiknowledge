"""ข้อ 41 — f′(1) = b + 3 = 5 and f(1) = a + b + 1 = 18 give b = 2, a = 15. The integral is 30 + 4 + 4 = 38.

The line is y = mx + c. ``check`` finds a and b from trial values and uses Simpson's rule."""
from fractions import Fraction

PARAMS = {'m': 5, 'c': 13}
ANSWER = 38
VARIANTS = [{'m': 3}, {'c': 0}, {'m': -2, 'c': 7}]


def solve(m, c):
    b = m - 3
    return 2 * (m + c - 1 - b) + 2 * b + 4


def check(m, c):
    f = lambda x, a, b: a + b * x + x ** 3
    for b in range(-50, 51):
        a = m + c - f(1, 0, b)
        # f(x) − (mx + c) has a double root at 1: the slopes of f from both sides average to m
        h = Fraction(1, 1000)
        if abs((f(1 + h, a, b) - f(1 - h, a, b)) / (2 * h) - m) < Fraction(1, 100):
            return Fraction(2, 6) * (f(0, a, b) + 4 * f(1, a, b) + f(2, a, b))
    return None
