"""ข้อ 4 — tan 2α = 3/4 for tan α = 1/3, so sin 4α = 24/25; tan(2 arctan 1/7) = 7/24; the product is 7/25.

``solve`` uses the double-angle formulas in fractions; ``check`` evaluates the expression in floating point."""
import math
from fractions import Fraction

PARAMS = {'a': 3, 'b': 7}
ANSWER = Fraction(7, 25)
VARIANTS = [{'a': 2}, {'b': 5}, {'a': 4, 'b': 3}]


def solve(a, b):
    dbl = lambda t: 2 * t / (1 - t * t)
    t = dbl(Fraction(1, a))
    return 2 * t / (1 + t * t) * dbl(Fraction(1, b))


def check(a, b):
    return math.sin(4 * math.atan(1 / a)) * math.tan(2 * math.atan(1 / b))
