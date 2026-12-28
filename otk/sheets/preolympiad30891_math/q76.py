"""ข้อ 76 — With equal sides s and base s/2 + 4: 5s/2 + 4 = 64, s = 24, so the base is 16 cm.

``check`` tries whole bases."""
from fractions import Fraction

PARAMS = {'perimeter': 64, 'more': 4}
ANSWER = 16
VARIANTS = [{'perimeter': 44}, {'more': 9}, {'perimeter': 57, 'more': 7}]


def solve(perimeter=64, more=4):
    side = Fraction(2 * (perimeter - more), 5)
    return side / 2 + more


def check(perimeter=64, more=4):
    return next(b for b in range(1, perimeter) if b == Fraction(perimeter - b, 4) + more)
