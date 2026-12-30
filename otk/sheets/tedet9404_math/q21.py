"""ข้อ 21 — The triangle has angles 70°, 50° and 60°; x = 60 and y = 25.

``check`` turns the edges by the folds; p is the angle on top."""
from fractions import Fraction

PARAMS = {'p': 70}
ANSWER = 85
VARIANTS = [{'p': 80}]


def solve(p=70):
    left = 180 - p - 50
    x = Fraction(180 - left, 2)
    y = Fraction(50, 2)
    return x + y


def check(p=70):
    # a fold halves the angle between the edge before and after
    x = next(x for x in range(1, 180) if 180 - 2 * x == 180 - p - 50)
    left_of_p = 180 - p - 2 * 25
    assert left_of_p == 180 - 2 * x
    return x + 25

