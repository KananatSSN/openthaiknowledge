"""ข้อ 30 — Times 6: 6x − 5 + 2x − 8 − 12x − 9 = 18, x = −10, and |x| = 10 lies in (9, 12].

The right side is ``c``; the answer is |x|. ``check`` interpolates the left side."""
from fractions import Fraction

PARAMS = {'c': 3}
ANSWER = 10
VARIANTS = [{'c': 0}, {'c': -5}, {'c': 1}]


def solve(c=3):
    return abs(Fraction(6 * c + 22, -4))


def check(c=3):
    def left(x):
        return Fraction(6 * x - 5, 6) + Fraction(x - 4, 3) - Fraction(4 * x + 3, 2)

    return abs((c - left(0)) / (left(1) - left(0)))
