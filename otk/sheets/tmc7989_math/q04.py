"""ข้อ 4 — With the sides 2s and s the triangle has 4 small triangles and the hexagon 6: 2 : 3.

``check`` measures both areas from the perimeter; n is the number of sides of the second figure."""
from fractions import Fraction
from math import pi, tan

PARAMS = {'n': 6}
ANSWER = Fraction(2, 3)
VARIANTS = [{'n': 3}]


def solve(n=6):
    return {6: Fraction(4, 6), 3: Fraction(1)}[n]


def check(n=6):
    def area(k, around=12.0):
        side = around / k
        return k * side * side / (4 * tan(pi / k))
    return Fraction(area(3) / area(n)).limit_denominator(100)

