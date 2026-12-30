"""ข้อ 15 — x = 2 and y = 5 in 8x²y².

``check`` finds x by trying and computes the powers; c is the 4."""
from fractions import Fraction

PARAMS = {'c': 4}
ANSWER = 800
VARIANTS = [{'c': 5}]


def solve(c=4):
    x = c - 2
    return 8 * (x * (2 * x + 1)) ** 2


def check(c=4):
    x = next(x for x in range(-50, 51) if 3 * x - 2 * (2 * x + 1) == -c)
    y = 2 * x + 1
    return Fraction((-2 * x ** 2 * y ** 3) ** 2, (x * y * y) ** 3) * 2 * x * y * y

