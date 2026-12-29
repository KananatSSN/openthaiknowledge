"""ข้อ 26 — The roots are 0, 5/3, −2 and 7, so −7 is not one.

x²(3x − 5)(x + p)(x − q) = 0; the answer lists the options that are not roots. ``check`` substitutes."""
from fractions import Fraction

PARAMS = {'p': 2, 'q': 7}
ANSWER = (-7,)
VARIANTS = [{'p': 7}, {'p': 1}, {'q': -7}]
OPTIONS = (Fraction(-7), Fraction(-2), Fraction(0), Fraction(5, 3))


def solve(p=2, q=7):
    return tuple(x for x in OPTIONS if x not in (0, Fraction(5, 3), -p, q))


def check(p=2, q=7):
    return tuple(x for x in OPTIONS if x * x * (3 * x - 5) * (x + p) * (x - q) != 0)
