"""ข้อ 4 — The three cuts across the length, the width and the height double the faces.

``check`` adds the surfaces of the small boxes; n is the 3 parts of the length."""
from fractions import Fraction

PARAMS = {'n': 3}
ANSWER = 760
VARIANTS = [{'n': 4}]


def solve(n=3):
    return 2 * 80 * 2 + 2 * 50 * 2 + 2 * 40 * n


def check(n=3):
    a, b, c = Fraction(10, n), Fraction(8, 2), Fraction(5, 2)
    return n * 2 * 2 * 2 * (a * b + b * c + c * a)

