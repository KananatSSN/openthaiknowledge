"""ข้อ 41 — 2(x + 2) + x = 4 gives x = 0, y = 2.

2y + x = p and y = x + q. ``check`` walks along the second line."""
from fractions import Fraction

PARAMS = {'p': 4, 'q': 2}
ANSWER = (0, 2)
VARIANTS = [{'p': 10}, {'q': -1}, {'p': 1, 'q': 5}]


def solve(p=4, q=2):
    x = Fraction(p - 2 * q, 3)
    return (x, x + q)


def check(p=4, q=2):
    return next((x, x + q) for x in range(-100, 101) if 2 * (x + q) + x == p)
