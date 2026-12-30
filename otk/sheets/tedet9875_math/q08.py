"""ข้อ 8 — x = 59.5° and y = 30.5°.

``check`` works with the parallels: x and y make a right angle; c is angle ACB."""
from fractions import Fraction

PARAMS = {'c': 65}
ANSWER = 29
VARIANTS = [{'c': 60}]


def solve(c=65):
    tower = 90 - Fraction(11, 2)
    x = tower - (90 - c)
    y = 180 - tower - c
    return abs(x - y)


def check(c=65):
    # half degrees; the line through A parallel to l splits the right angle
    y = next(y for y in range(1, 180) if y + 2 * c == 2 * 90 + 11)
    return abs((180 - y) - y) / 2

