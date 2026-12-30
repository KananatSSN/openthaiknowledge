"""ข้อ 27 — 36/52.

``check`` goes through the fractions; a and b are the 9 and the 13."""
from fractions import Fraction

PARAMS = {'a': 9, 'b': 13}
ANSWER = 36
VARIANTS = [{'a': 3, 'b': 5}]


def solve(a=9, b=13):
    return a * Fraction(16, b - a)


def check(a=9, b=13):
    return next(k for k in range(1, 999) if k * b == (k + 16) * a)

