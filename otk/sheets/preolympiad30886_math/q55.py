"""ข้อ 55 — (x³ + 2)(v − 5) = (x³ + 2)(3x − 5), so v = 3x.

The answer is the value of v at the sample x. ``check`` solves the printed equation there."""
from fractions import Fraction

PARAMS = {'x': 4}
ANSWER = 12
VARIANTS = [{'x': 1}, {'x': -5}, {'x': 9}]


def solve(x=4):
    return 3 * x


def check(x=4):
    c = x ** 3 + 2
    return Fraction(c * (3 * x - 5) + 5 * c, c)
