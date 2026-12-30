"""ข้อ 15 — ((x − 3)(x + 1)/x²) · x/(3 − x) = −(x + 1)/x = −1 − 1/x.

``check`` puts x into the first form; x is a sample number."""
from fractions import Fraction

PARAMS = {'x': 5}
ANSWER = Fraction(-6, 5)
VARIANTS = [{'x': 7}]


def solve(x=5):
    return -1 - Fraction(1, x)


def check(x=5):
    x = Fraction(x)
    return (1 - 2 / x - 3 / x ** 2) / (3 / x - 1)

