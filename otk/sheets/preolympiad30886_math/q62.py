"""ข้อ 62 — x = 4 and y = 9, so |x − y| = 5.

6x − 5y + p = 0, 7x = 3y + q. ``check`` searches the integers."""
from fractions import Fraction

PARAMS = {'p': 21, 'q': 1}
ANSWER = 5
VARIANTS = [{'p': 3, 'q': 5}, {'p': -13, 'q': 18}, {'p': -16, 'q': 13}]


def solve(p=21, q=1):
    x = Fraction(3 * p + 5 * q, 17)
    y = Fraction(7 * p + 6 * q, 17)
    return abs(x - y)


def check(p=21, q=1):
    found = [abs(x - y) for x in range(-60, 61) for y in range(-60, 61) if 6 * x - 5 * y + p == 0 and 7 * x == 3 * y + q]
    return found[0] if len(found) == 1 else None
