"""ข้อ 15 — The value is 1 + 1/(x² + x + 1), largest at x = −1/2 where it is 7/3; the sum is 11/6.

``check`` searches the largest value; c is the 2 in the numerator."""
from fractions import Fraction

PARAMS = {'c': 2}
ANSWER = Fraction(11, 6)
VARIANTS = [{'c': 3}]


def solve(c=2):
    return Fraction(-1, 2) + 1 + (c - 1) * Fraction(4, 3)


def check(c=2):
    best = max((((x * x + x + c) / (x * x + x + 1), x) for x in (Fraction(k, 100) for k in range(-500, 501))))
    return best[0] + best[1]

