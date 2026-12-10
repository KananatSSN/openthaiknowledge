"""ข้อ 4 — 24/32 in lowest terms is 3/4 (option 3).

The answer is (numerator, denominator) in lowest terms. ``check`` divides by common factors from the largest down."""

from fractions import Fraction

PARAMS = {'a': 24, 'b': 32}
ANSWER = (3, 4)
VARIANTS = [{'a': 20}, {'b': 36}, {'a': 45, 'b': 60}]


def solve(a=24, b=32):
    v = Fraction(a, b)
    return (v.numerator, v.denominator)


def check(a=24, b=32):
    for d in range(min(a, b), 0, -1):
        if a % d == 0 and b % d == 0:
            return (a // d, b // d)
    return None
