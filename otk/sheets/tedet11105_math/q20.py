"""ข้อ 20 — 4 and 9.

``check`` multiplies the fractions; a is the numerator of 2/7."""
from fractions import Fraction

PARAMS = {'a': 2}
ANSWER = 13
VARIANTS = [{'a': 4}]


def solve(a=2):
    return sum(d for d in range(1, 10) if ((d + Fraction(a, 7)) * Fraction(3, 5) * Fraction(7, 3)).denominator == 1)


def check(a=2):
    return sum(d for d in range(1, 10) if (7 * d + a) * 3 * 7 % (7 * 5 * 3) == 0)

