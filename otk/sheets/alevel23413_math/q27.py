"""ข้อ 27 — a₂, a₄, a₆ are again geometric: 3, 81, 2187.

``check`` finds the ratio √27 and the first term."""
from fractions import Fraction

PARAMS = {'a2': 3, 'a4': 81}
ANSWER = 2187
VARIANTS = [{'a2': 5, 'a4': 20}, {'a4': 48}, {'a2': 2, 'a4': 50}]


def solve(a2=3, a4=81):
    return Fraction(a4 * a4, a2)


def check(a2=3, a4=81):
    r = (a4 / a2) ** 0.5
    return a2 / r * r ** 5
