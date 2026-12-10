"""ข้อ 1.1 — (1 + 1/n) = (n + 1)/n telescopes from 4/3 to 9/8: the product is 9/3 = 3.

The answer is the product. ``check`` multiplies the factors exactly."""

from fractions import Fraction

PARAMS = {'a': 3, 'b': 8}
ANSWER = 3
VARIANTS = [{'b': 11}, {'a': 2}, {'a': 4, 'b': 15}]


def solve(a=3, b=8):
    v = Fraction(b + 1, a)
    return int(v) if v.denominator == 1 else float(v)


def check(a=3, b=8):
    v = Fraction(1)
    for n in range(a, b + 1):
        v *= 1 + Fraction(1, n)
    return int(v) if v.denominator == 1 else float(v)
