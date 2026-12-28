"""ข้อ 47 — 3(x − 3) − 4x + 36 = 0 gives x = 27.

(x − a)/4 − x/3 + b = 0. ``check`` tries whole numbers."""
from fractions import Fraction

PARAMS = {'a': 3, 'b': 3}
ANSWER = 27
VARIANTS = [{'a': 5}, {'b': 1}, {'a': -2, 'b': 6}]


def solve(a=3, b=3):
    return 12 * b - 3 * a


def check(a=3, b=3):
    return next(x for x in range(-500, 501) if Fraction(x - a, 4) - Fraction(x, 3) + b == 0)
