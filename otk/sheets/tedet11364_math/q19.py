"""ข้อ 19 — The lune has the area of the triangle ACD.

``check`` subtracts the segment with the ratio 3; a is the side 18 cm."""
from fractions import Fraction

PARAMS = {'a': 18}
ANSWER = 162
VARIANTS = [{'a': 12}]


def solve(a=18):
    return Fraction(a * a, 2)


def check(a=18):
    R2 = Fraction(a * a, 2)                      # the square of the radius of the circle
    half_circle = 3 * R2 / 2
    segment = Fraction(3 * a * a, 4) - Fraction(a * a, 2)
    return half_circle - segment

