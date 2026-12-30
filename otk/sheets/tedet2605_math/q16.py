"""ข้อ 16 — With n = 12345 the fraction is (7n − 28)/(n − 4) = 7.

``check`` computes the numbers; c is the 53."""
from fractions import Fraction

PARAMS = {'c': 53}
ANSWER = 7
VARIANTS = [{'c': 12366}]


def solve(c=53):
    n = 12345
    return Fraction(7 * n + 25 - c, n - 4)


def check(c=53):
    return Fraction(12350 ** 2 - 12345 * 12348 - c, 12345 * 12350 - 12347 ** 2)

