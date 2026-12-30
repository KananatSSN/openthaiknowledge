"""ข้อ 1 — 25/9 + 3/2 = 77/18, so a + b = 95.

``check`` finds the fraction from the value in decimals; n is the 81."""
from fractions import Fraction

PARAMS = {'n': 81}
ANSWER = 95
VARIANTS = [{'n': 256}]


def solve(n=81):
    v = Fraction(5, 3) ** 2 + Fraction(round(n ** 0.25), 2)
    return v.numerator + v.denominator


def check(n=81):
    value = (27 / 125) ** (-2 / 3) + (n / 16) ** 0.25
    for q in range(1, 200):
        p = round(value * q)
        if abs(p / q - value) < 1e-9:
            return p + q
    return None
