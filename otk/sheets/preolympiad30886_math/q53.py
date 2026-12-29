"""ข้อ 53 — x³(x + 1) − 27(x + 1) = (x³ − 27)(x + 1) = ½(x³ − 27)(2x + 2).

The answer is the option equal to the polynomial at the sample x. ``check`` tests five points,
enough for degree 4."""
from fractions import Fraction

PARAMS = {'x': 2}
ANSWER = 'ก'
VARIANTS = [{'x': 5}, {'x': -4}, {'x': 7}]
OPTIONS = {'ก': lambda x: Fraction((x ** 3 - 27) * (2 * x + 2), 2), 'ข': lambda x: (x ** 3 - 1) * (x + 27),
           'ค': lambda x: Fraction((x ** 3 + 27) * (2 * x - 2), 2), 'ง': lambda x: (x ** 3 + 1) * (x - 27)}


def solve(x=2):
    return ', '.join(k for k, f in OPTIONS.items() if f(x) == (x ** 3 - 27) * (x + 1))


def check(x=2):
    points = (x, 0, 1, -2, 10, 11)
    return ', '.join(k for k, f in OPTIONS.items() if all(f(t) == t ** 4 + t ** 3 - 27 * t - 27 for t in points))
