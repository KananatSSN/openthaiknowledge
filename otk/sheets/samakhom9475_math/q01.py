"""ข้อ 1 — f(f(x)) = x, so an odd number of steps leaves f(x) = 3/x.

``check`` applies f to a number; n is the number of times."""
from fractions import Fraction

PARAMS = {'n': 101}
ANSWER = '3/x'
VARIANTS = [{'n': 100}]


def solve(n=101):
    return '3/x' if n % 2 else 'x'


def check(n=101):
    x = value = Fraction(7, 2)
    for _ in range(n):
        value = 3 / value
    options = {'x': x, '3/x': 3 / x, '3¹⁰¹x': 3 ** 101 * x, '3¹⁰¹/x': 3 ** 101 / x}
    return ', '.join(k for k, v in options.items() if v == value)
