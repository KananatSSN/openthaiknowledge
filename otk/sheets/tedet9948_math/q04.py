"""ข้อ 4 — The base is a triangle with the legs 4 and (12 − 6)/2 = 3.

``check`` finds the leg from the slanted side; h is the 6 cm."""
from fractions import Fraction

PARAMS = {'h': 6}
ANSWER = 36
VARIANTS = [{'h': 4}]


def solve(h=6):
    return Fraction(4 * (12 - h), 4) * h


def check(h=6):
    leg = Fraction(12 - h, 2)
    assert h != 6 or 4 * 4 + leg * leg == 5 * 5
    return sum(leg * 4 / 2 for _ in range(h))

