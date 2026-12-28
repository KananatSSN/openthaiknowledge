"""ข้อ 40 — At x = 0, 3y = 9, so the graph meets the Y axis at (0, 3).

py + qx = c. ``check`` runs the line back from two other points."""
from fractions import Fraction

PARAMS = {'p': 3, 'q': 2, 'c': 9}
ANSWER = (0, 3)
VARIANTS = [{'c': 12}, {'p': 4, 'c': 2}, {'p': -5, 'q': 1, 'c': 10}]


def solve(p=3, q=2, c=9):
    return (0, Fraction(c, p))


def check(p=3, q=2, c=9):
    y1, y2 = Fraction(c - q, p), Fraction(c - 2 * q, p)
    return (0, 2 * y1 - y2)
