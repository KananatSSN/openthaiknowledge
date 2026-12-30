"""ข้อ 12 — The petals are bounded by the four half circles: 4 · 11 = 44.

``check`` adds the eight quarter arcs of the petals; a is the side."""
from fractions import Fraction

PARAMS = {'a': 7}
ANSWER = 44
VARIANTS = [{'a': 14}]


def solve(a=7):
    return 4 * 11 * a // 7


def check(a=7):
    quarter = Fraction(22, 7) * a / 4
    return sum(quarter for petal in range(4) for side in range(2))

