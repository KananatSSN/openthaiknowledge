"""ข้อ 19 — (x − y) − y²(3 − x) = 8 + 18.

``check`` computes the fractions; y is the −3."""
from fractions import Fraction

PARAMS = {'y': -3}
ANSWER = 26
VARIANTS = [{'y': -2}]


def solve(y=-3):
    return (5 - y) - y * y * (3 - 5)


def check(y=-3):
    x = 5
    return Fraction(x * x * y - x * y * y, x * y) - Fraction(3 * x * y * y - x * x * y * y, x)

