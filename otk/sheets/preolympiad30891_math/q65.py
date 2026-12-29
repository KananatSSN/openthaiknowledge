"""ข้อ 65 — (x² − 1)/((1 − x)(x + 1)) = −1, so the value is −2(x − 2) = 4 − 2x.

2(x² − 1)(x − c)/((1 − x)(x + 1)); the answer is (coefficient of x, constant).
``check`` divides at two values of x."""
from fractions import Fraction

PARAMS = {'c': 2}
ANSWER = (-2, 4)
VARIANTS = [{'c': 5}, {'c': -3}, {'c': 0}]


def solve(c=2):
    return (-2, 2 * c)


def check(c=2):
    def f(x):
        return Fraction(2 * (x * x - 1) * (x - c), (1 - x) * (x + 1))

    slope = f(3) - f(2)
    return (slope, f(2) - 2 * slope)
