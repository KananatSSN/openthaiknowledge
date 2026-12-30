"""ข้อ 6 — (x + y)(x − y) − 7(x + y).

``check`` solves for x and y; d is the 15."""
from fractions import Fraction

PARAMS = {'d': 15}
ANSWER = 72
VARIANTS = [{'d': 11}]


def solve(d=15):
    return 9 * d - 7 * 9


def check(d=15):
    x, y = Fraction(9 + d, 2), Fraction(9 - d, 2)
    return x * x - 7 * x - 7 * y - y * y

