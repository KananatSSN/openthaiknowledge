"""ข้อ 5 — 45(x + 1) + 20(x − 1) = 6(x + 3) gives x = −7/59, and −7/59 + 66/59 = 1.

``check`` finds the zero of a linear function; c is the 3 in x + 3."""
from fractions import Fraction

PARAMS = {'c': 3}
ANSWER = 1
TOL = 1e-09
VARIANTS = [{'c': 62}]


def solve(c=3):
    return (6 * c - 25 + 66) / 59


def check(c=3):
    def f(x):
        return Fraction(3, 2) * (x + 1) + Fraction(2, 3) * (x - 1) - Fraction(1, 5) * (x + c)
    x = -f(0) / (f(1) - f(0))
    return float(x + Fraction(66, 59))

