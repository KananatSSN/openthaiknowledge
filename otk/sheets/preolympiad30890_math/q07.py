"""ข้อ 7 — The tank is 4/3 × 3 × 8/3 = 32/3 m³; ¾ of it is 8 m³, so each of 100 gallons holds 80,000 cm³.

``check`` works in centimetres."""
from fractions import Fraction

PARAMS = {'width': Fraction(4, 3), 'cans': 100}
ANSWER = 80_000
VARIANTS = [{'cans': 200}, {'width': Fraction(2, 3)}, {'width': Fraction(2), 'cans': 50}]


def solve(width=Fraction(4, 3), cans=100):
    return width ** 3 * Fraction(9, 4) ** 2 * Fraction(8, 9) * Fraction(3, 4) / cans * 10 ** 6


def check(width=Fraction(4, 3), cans=100):
    w = 100 * width
    long = w * 9 / 4
    high = long * 8 / 9
    return w * long * high * 3 / 4 / cans
