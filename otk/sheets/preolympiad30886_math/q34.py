"""ข้อ 34 — (x² − 3x)/(x(3 − x)) = −1, so the value is −3(x + 2) = −3x − 6.

3(x² − c²)(x² − 3x)/(x(x − c)(3 − x)); the answer is (coefficient of x, constant).
``check`` divides at two values."""
from fractions import Fraction

PARAMS = {'c': 2}
ANSWER = (-3, -6)
VARIANTS = [{'c': 5}, {'c': -4}, {'c': 1}]


def solve(c=2):
    return (-3, -3 * c)


def check(c=2):
    def f(x):
        return Fraction(3 * (x * x - c * c) * (x * x - 3 * x), x * (x - c) * (3 - x))

    slope = f(8) - f(7)
    return (slope, f(7) - 7 * slope)
