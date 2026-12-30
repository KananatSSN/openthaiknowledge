"""ข้อ 1 — 7/450 − 1/180 = 14/900 − 5/900 = 0.01.

``check`` uses exact fractions; a is the 7."""
from fractions import Fraction

PARAMS = {'a': 7}
ANSWER = 0.01
TOL = 1e-12
VARIANTS = [{'a': 10}]


def solve(a=7):
    return (2 * a - 5) / 900


def check(a=7):
    return float(Fraction(a, 2 * 3 ** 2 * 5 ** 2) - Fraction(1, 2 ** 2 * 3 ** 2 * 5))

