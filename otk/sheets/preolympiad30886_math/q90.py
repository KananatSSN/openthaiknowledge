"""ข้อ 90 — A pyramid needs three times the height of a prism on the same base: 9 m.

``check`` works out both volumes."""
from fractions import Fraction

PARAMS = {'side': 4, 'h': 3}
ANSWER = 9
VARIANTS = [{'h': 5}, {'side': 6, 'h': 2}, {'side': 3, 'h': 7}]


def solve(side=4, h=3):
    return 3 * h


def check(side=4, h=3):
    return next(H for H in range(1, 200) if Fraction(side * side * H, 3) == side * side * h)
