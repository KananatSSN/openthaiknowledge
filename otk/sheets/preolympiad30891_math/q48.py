"""ข้อ 48 — 10 − 2x = 4x − 32 gives x = 7.

((7x + p) − 3(5 + 3x))/(x − 8) = k. ``check`` tests sixths in the printed form."""
from fractions import Fraction

PARAMS = {'p': 25, 'k': 4}
ANSWER = 7
VARIANTS = [{'p': 13}, {'k': 1}, {'p': 21, 'k': 2}]


def solve(p=25, k=4):
    return Fraction(p - 15 + 8 * k, k + 2)


def check(p=25, k=4):
    for i in range(-600, 601):
        x = Fraction(i, 12)
        if x != 8 and ((7 * x + p) - 3 * (5 + 3 * x)) / (x - 8) == k:
            return x
