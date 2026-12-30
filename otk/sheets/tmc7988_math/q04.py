"""ข้อ 4 — 22/7 − 3.14 = 1/350; times 196 it is 0.56 and times 28 it is 0.08.

The answer is the pair (difference of the areas, difference of the circumferences); ``check`` works in whole
hundredths; r is the radius."""
from fractions import Fraction

PARAMS = {'r': 14}
ANSWER = (0.56, 0.08)
VARIANTS = [{'r': 7}]


def solve(r=14):
    d = Fraction(1, 350)
    return float(d * r * r), float(d * 2 * r)


def check(r=14):
    area = Fraction(2200 * r * r, 7) - 314 * r * r
    around = Fraction(4400 * r, 7) - 628 * r
    return float(area / 100), float(around / 100)

