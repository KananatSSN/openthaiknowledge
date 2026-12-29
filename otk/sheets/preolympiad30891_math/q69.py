"""ข้อ 69 — x²(x + 4y)(x − 2y)/(x²(x − 2y)) = x + 4y.

The answer is the matching option at the sample x, y. ``check`` divides the printed polynomials."""
from fractions import Fraction

PARAMS = {'x': 5, 'y': 1}
ANSWER = 'ง'
VARIANTS = [{'y': 3}, {'x': -2, 'y': 5}, {'x': 7, 'y': -2}]


def options(x, y):
    return {'ก': Fraction(1, x + 4 * y), 'ข': Fraction(1, x - 4 * y), 'ค': Fraction(x - 4 * y), 'ง': Fraction(x + 4 * y)}


def solve(x=5, y=1):
    value = Fraction(x * x * (x + 4 * y) * (x - 2 * y), x * x * (x - 2 * y))
    return ', '.join(k for k, v in options(x, y).items() if v == value)


def check(x=5, y=1):
    value = Fraction(x ** 4 + 2 * x ** 3 * y - 8 * x * x * y * y, x ** 3 - 2 * x * x * y)
    return ', '.join(k for k, v in options(x, y).items() if v == value)
