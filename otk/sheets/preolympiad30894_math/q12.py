"""ข้อ 12 — (x + 5)²(x − 3)(x + 3)/((x + 5)(x − 3)) = (x + 5)(x + 3) = x² + 8x + 15.

(x + p)²(x² − q²)/((x + p)(x − q)); the answer is the coefficients. ``check`` divides at three values."""
from fractions import Fraction

PARAMS = {'p': 5, 'q': 3}
ANSWER = (1, 8, 15)
VARIANTS = [{'p': 2}, {'q': -4}, {'p': -7, 'q': 1}]


def solve(p=5, q=3):
    return (1, p + q, p * q)


def check(p=5, q=3):
    def f(x):
        return Fraction((x * x + 2 * p * x + p * p) * (x * x - q * q), (x + p) * (x - q))

    y0, y1, y2 = f(20), f(21), f(22)
    a = (y2 - 2 * y1 + y0) / 2
    b = y1 - y0 - 41 * a
    return (a, b, y0 - 400 * a - 20 * b)
