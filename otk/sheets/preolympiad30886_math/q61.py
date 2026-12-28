"""ข้อ 61 — 1.5 times the first equation is 9x − 4.5y = 12, not 10: parallel lines, no solution.

The second right side is ``c``. ``check`` looks for points of the first line on the second."""
from fractions import Fraction

PARAMS = {'c': 10}
ANSWER = 'ก'
VARIANTS = [{'c': 12}, {'c': 0}, {'c': 7}]


def solve(c=10):
    assert Fraction(9, 6) == Fraction(-9, 2) / -3
    return 'ง' if c == 8 * Fraction(9, 6) else 'ก'


def check(c=10):
    points = [(x, Fraction(6 * x - 8, 3)) for x in range(-10, 11)]
    hits = sum(9 * x - Fraction(9, 2) * y == c for x, y in points)
    return {0: 'ก', 1: 'ข', 2: 'ค'}.get(hits, 'ง')
