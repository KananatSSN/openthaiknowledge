"""ข้อ 6 — Three times 16 2/3.

``check`` works in thirds; t is the time."""
from fractions import Fraction

PARAMS = {'t': 3}
ANSWER = 50
VARIANTS = [{'t': 6}]


def solve(t=3):
    return t * (16 + Fraction(2, 3))


def check(t=3):
    thirds = 0
    for _ in range(t):
        thirds += 3 * 16 + 2
    return thirds / 3

