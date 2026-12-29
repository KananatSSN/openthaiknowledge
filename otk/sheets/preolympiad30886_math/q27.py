"""ข้อ 27 — One part is 28/7 = 4 cm, so the perimeter is 15·4 = 60 cm.

``check`` finds the sides first."""
from fractions import Fraction

PARAMS = {'ratio': (3, 5, 7), 'longest': 28}
ANSWER = 60
VARIANTS = [{'longest': 35}, {'ratio': (4, 5, 6), 'longest': 18}, {'ratio': (5, 12, 13), 'longest': 39}]


def solve(ratio=(3, 5, 7), longest=28):
    return Fraction(longest * sum(ratio), max(ratio))


def check(ratio=(3, 5, 7), longest=28):
    a, b, c = ratio
    part = next(k for k in range(1, 100) if k * c == longest)
    return a * part + b * part + c * part
