"""ข้อ 27 — The corners are (0, 0), (90, 30) and (42, 126): the area is (90 · 126 − 42 · 30)/2 = 5040.

``check`` integrates the height of the triangle; k is the 210."""
from fractions import Fraction

PARAMS = {'k': 210}
ANSWER = 5040
VARIANTS = [{'k': 70}]


def solve(k=210):
    p, q = (Fraction(3 * k, 7), Fraction(k, 7)), (Fraction(k, 5), Fraction(3 * k, 5))
    return float((p[0] * q[1] - q[0] * p[1]) / 2)


def check(k=210):
    # heights: 3x − x/3 up to x = k/5, then k − 2x − x/3 down to 0 at x = 3k/7
    m, end = Fraction(k, 5), Fraction(3 * k, 7)
    top = 3 * m - m / 3
    assert top == k - 2 * m - m / 3 and k - 2 * end - end / 3 == 0
    return float(top * m / 2 + top * (end - m) / 2)
