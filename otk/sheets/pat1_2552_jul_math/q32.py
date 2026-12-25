"""ข้อ 32 — f = x³ + x²/2 − 5x + 1; the odd terms cancel and ⅓ + 2 = 7/3.

f(0) is ``c``. ``check`` uses Simpson's rule, exact for a cubic."""
from fractions import Fraction

PARAMS = {'c': 1}
ANSWER = Fraction(7, 3)
VARIANTS = [{'c': 0}, {'c': -2}, {'c': 5}]


def solve(c):
    return Fraction(1, 3) + 2 * c


def check(c):
    f = lambda x: x ** 3 + Fraction(x * x, 2) - 5 * x + c
    return (f(-1) + 4 * f(0) + f(1)) / 3
