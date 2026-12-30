"""ข้อ 21 — 30/42.

``check`` goes through the fractions; a and b are the 5 and the 7."""
from fractions import Fraction

PARAMS = {'a': 5, 'b': 7}
ANSWER = 24
VARIANTS = [{'a': 3, 'b': 4}]


def solve(a=5, b=7):
    k = Fraction(12, b - a)
    return a * k - 7 + 1


def check(a=5, b=7):
    n = 1
    while b * (6 + n) != a * (18 + n):
        n += 1
    return n

