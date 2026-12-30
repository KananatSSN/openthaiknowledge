"""ข้อ 22 — x = 1.95/0.15 = 13 and y = 4.8/0.15 = 32.

``check`` tries tank sizes and levels; p is the 15 percent."""
from fractions import Fraction

PARAMS = {'p': 15}
ANSWER = 45
VARIANTS = [{'p': 30}]


def solve(p=15):
    return Fraction(195, p) + Fraction(480, p)


def check(p=15):
    x = next(Fraction(k, 10) for k in range(1, 5000) if Fraction(k, 10) * p == 195)
    y = next(Fraction(k, 10) for k in range(1, 5000) if Fraction(k, 10) * p == 480)
    assert (y - Fraction(48, 10)) / y == 1 - Fraction(195, 100) / x
    return x + y

