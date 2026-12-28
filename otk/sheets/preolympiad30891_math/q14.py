"""ข้อ 14 — 3/2 + 7/3 − 7/6 = 8/3 = 2 2/3.

(1 7/8 ÷ 1 1/4) + 2 1/3 − (1/3 × ``last``). ``check`` works over the common denominator 24."""
from fractions import Fraction

PARAMS = {'last': Fraction(7, 2)}
ANSWER = Fraction(8, 3)
VARIANTS = [{'last': Fraction(1, 2)}, {'last': Fraction(5)}, {'last': Fraction(9, 4)}]


def solve(last=Fraction(7, 2)):
    return Fraction(15, 8) / Fraction(5, 4) + Fraction(7, 3) - Fraction(1, 3) * last


def check(last=Fraction(7, 2)):
    return (36 + 56 - 8 * last) / 24
