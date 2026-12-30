"""ข้อ 18 — AC = CE = 26 with a right angle at C.

``check`` takes the trapezium less the two triangles; b is the 10 cm."""
from fractions import Fraction

PARAMS = {'b': 10}
ANSWER = 338
VARIANTS = [{'b': 18}]


def solve(b=10):
    return Fraction(b * b + 24 * 24, 2)


def check(b=10):
    whole = Fraction((24 + b) * (b + 24), 2)
    return whole - 2 * Fraction(b * 24, 2)

