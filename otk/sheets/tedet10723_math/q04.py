"""ข้อ 4 — The product of the roots is (9 − 21)/4 = −3.

``check`` puts the root into the equation; r is the 21."""
from fractions import Fraction
from math import sqrt

PARAMS = {'r': 21}
ANSWER = 3
VARIANTS = [{'r': 29}]


def solve(r=21):
    return Fraction(r - 9, 4)


def check(r=21):
    x = (3 + sqrt(r)) / 2
    return round(x * x - 3 * x, 9)

