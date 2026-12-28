"""ข้อ 46 — 3x − 2 + 8x = 86 gives x = 8.

(px − q)/2 + 4x = c. ``check`` interpolates the left side."""
from fractions import Fraction

PARAMS = {'p': 3, 'q': 2, 'c': 43}
ANSWER = 8
VARIANTS = [{'c': 21}, {'p': 5}, {'q': 7, 'c': 13}]


def solve(p=3, q=2, c=43):
    return Fraction(2 * c + q, p + 8)


def check(p=3, q=2, c=43):
    def left(x):
        return Fraction(p * x - q, 2) + 4 * x

    return (c - left(0)) / (left(1) - left(0))
