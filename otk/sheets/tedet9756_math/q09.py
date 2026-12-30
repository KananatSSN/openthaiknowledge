"""ข้อ 9 — The digits are 1 + 4 and 2 + 4 without a carry.

``check`` computes the sum exactly; m is the place 200."""
from fractions import Fraction

PARAMS = {'m': 200}
ANSWER = 11
VARIANTS = [{'m': 201}]


def solve(m=200):
    at = lambda n: (3, 1, 2)[n % 3] + (4, 1, 2, 3)[n % 4]
    return at(100) + at(m)


def check(m=200):
    x = Fraction(123, 999) + Fraction(1234, 9999)
    place = lambda n: int(x * 10 ** n) % 10
    return place(100) + place(m)

