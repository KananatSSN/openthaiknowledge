"""ข้อ 2 — 9(x − 3) = 5x − 7 gives x = 5, in (−10, 8].

``check`` searches for the number; v is the value of f."""
from fractions import Fraction

PARAMS = {'v': 9}
ANSWER = 5
VARIANTS = [{'v': 6}]


def solve(v=9):
    return (3 * v - 7) / (v - 5)


def check(v=9):
    found = [x for x in range(-200, 200) if x != 3 and Fraction(5 * x - 7, x - 3) == v]
    assert len(found) == 1
    return found[0]
