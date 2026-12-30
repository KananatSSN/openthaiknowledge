"""ข้อ 2 — (17.69 + 2.31)² = 400.

``check`` computes with exact fractions; b is the 2.31."""
from fractions import Fraction

PARAMS = {'b': 2.31}
ANSWER = 400
VARIANTS = [{'b': 12.31}]


def solve(b=2.31):
    return round((17.69 + b) ** 2, 9)


def check(b=2.31):
    x, y = Fraction('17.69'), Fraction(str(b))
    return x * x + 2 * x * y + y * y

