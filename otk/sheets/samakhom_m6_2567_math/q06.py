"""ข้อ 6 — √(x⁴ + 2024) ≈ x² + 1012/x², and then the root is about x√2(1 + 253/x⁴): the limit is 2024/4 = 506.

``c`` is the 2024. ``check`` works with 40 decimal places at a large x."""
from fractions import Fraction
from math import isqrt

PARAMS = {'c': 2024}
ANSWER = 506
TOL = 1e-6
VARIANTS = [{'c': 8}, {'c': 2567}, {'c': -20}]


def solve(c):
    return Fraction(c, 4)


def check(c):
    root = lambda v: Fraction(isqrt(int(v * 10 ** 120)), 10 ** 60)
    x = 10 ** 5
    return float(x ** 3 * root(2) * (root(x * x + root(x ** 4 + c)) - x * root(2)))
