"""ข้อ 11 — Half of 1,400.

``check`` pours in steps; b is the water in bucket B."""
from fractions import Fraction

PARAMS = {'b': 4300}
ANSWER = 700
VARIANTS = [{'b': 4500}]


def solve(b=4300):
    return Fraction(b - 2900, 2)


def check(b=4300):
    a, given = 2900, 0
    while a < b:
        a, b, given = a + 10, b - 10, given + 10
    return given

