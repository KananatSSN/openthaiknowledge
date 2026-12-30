"""ข้อ 21 — 6, 234 and 592 baht.

``check`` works in satang; c lists the numbers of coins."""
from fractions import Fraction

PARAMS = {'c': (24, 52, 16)}
ANSWER = 832
VARIANTS = [{'c': (24, 52, 18)}]


def solve(c=(24, 52, 16)):
    return c[0] * Fraction(1, 4) + c[1] * Fraction(9, 2) + c[2] * 37


def check(c=(24, 52, 16)):
    satang = 0
    for n, value in zip(c, (25, 450, 3700)):
        satang += n * value
    return satang / 100

