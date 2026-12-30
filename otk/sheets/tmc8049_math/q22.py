"""ข้อ 22 — (2, 1) = (1/7)(5, 7) + (1/7)(9, 0), so X = (1/7)((4, 1) + (3, −1)) = (1, 0) and x + y = 1.

``check`` finds A from the two equations and solves; p is the first part 2 of the last right side."""
from fractions import Fraction

PARAMS = {'p': 2}
ANSWER = 1
VARIANTS = [{'p': 11}]


def solve(p=2):
    u = Fraction(1, 7)
    v = (p - 5 * u) / 9
    return float(5 * u + 2 * v)


def check(p=2):
    # rows of A: 4a + b = 5, 3a − b = 9 and 4c + d = 7, 3c − d = 0
    a, c = Fraction(14, 7), Fraction(7, 7)
    b, d = 5 - 4 * a, 7 - 4 * c
    det = a * d - b * c
    x, y = (p * d - b) / det, (a - c * p) / det
    assert a * x + b * y == p and c * x + d * y == 1
    return float(x + y)
