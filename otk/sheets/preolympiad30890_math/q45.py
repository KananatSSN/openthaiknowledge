"""ข้อ 45 — The numbers are 8 and 7, with product 56.

Sum s and difference d. ``check`` searches."""
from fractions import Fraction

PARAMS = {'s': 15, 'd': 1}
ANSWER = 56
VARIANTS = [{'d': 5}, {'s': 20, 'd': 6}, {'s': 9, 'd': 13}]


def solve(s=15, d=1):
    return Fraction(s * s - d * d, 4)


def check(s=15, d=1):
    return next(a * (s - a) for a in range(-100, 101) if a - (s - a) == d)
