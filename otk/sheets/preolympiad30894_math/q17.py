"""ข้อ 17 — At (0, 2): 2a = 6, so a = 3.

ay + 3x = c meets the Y axis at (0, t). ``check`` tries the options and more."""
from fractions import Fraction

PARAMS = {'c': 6, 't': 2}
ANSWER = 3
VARIANTS = [{'c': 8}, {'t': -3}, {'c': 5, 't': 10}]


def solve(c=6, t=2):
    return Fraction(c, t)


def check(c=6, t=2):
    return next(a for a in (Fraction(i, 2) for i in range(-40, 41)) if a * t + 3 * 0 == c)
