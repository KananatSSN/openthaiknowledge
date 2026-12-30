"""ข้อ 25 — The values 1/2, 2, −1 repeat.

``check`` works out the fractions; m is the 99."""
from fractions import Fraction

PARAMS = {'m': 99}
ANSWER = 7
VARIANTS = [{'m': 98}]


def solve(m=99):
    A = (Fraction(-1), Fraction(1, 2), Fraction(2))
    return A[m % 3] ** 3 + A[200 % 3] ** 3


def check(m=99):
    v, at = Fraction(1, 2), {}
    for n in range(1, 201):
        at[n] = v
        v = 1 / (1 - v)
    return at[m] ** 3 + at[200] ** 3

