"""ข้อ 46 — 8x + 2y = 6 repeats 4x + y = 3, and that line crosses 3x − 4y = 5 once.

The third right side is ``c``. ``check`` solves the first two and tests the third."""
from fractions import Fraction

PARAMS = {'c': 6}
ANSWER = 'ข'
VARIANTS = [{'c': 5}, {'c': 0}, {'c': -6}]


def solve(c=6):
    assert 3 * 1 - -4 * 4 != 0                   # the first two lines are not parallel
    return 'ข' if c == 2 * 3 else 'ก'


def check(c=6):
    x = Fraction(5 + 4 * 3, 3 + 16)
    y = 3 - 4 * x
    assert 3 * x - 4 * y == 5
    return 'ข' if 8 * x + 2 * y == c else 'ก'
