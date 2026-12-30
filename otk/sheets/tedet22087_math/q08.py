"""ข้อ 8 — 5/100 = 1/20.

``check`` looks for the smallest denominator; h is the number of hundredths."""
from fractions import Fraction

PARAMS = {'h': 5}
ANSWER = 21
VARIANTS = [{'h': 15}]


def solve(h=5):
    x = Fraction(h, 100)
    return x.numerator + x.denominator


def check(h=5):
    for low in range(1, 101):
        if h * low % 100 == 0:
            return low + h * low // 100

