"""ข้อ 16 — The squares are 1/4 and 2/9 of the square on the leg.

``check`` places both squares in the triangle; s is the area 369."""
from fractions import Fraction
from math import sqrt

PARAMS = {'s': 369}
ANSWER = 328
VARIANTS = [{'s': 450}]


def solve(s=369):
    return Fraction(8 * s, 9)


def check(s=369):
    leg = 2 * sqrt(s)
    side = 0.0
    step = leg
    while step > 1e-12:                          # the largest square standing on the hypotenuse
        # its two outer corners cut off 45-degree triangles with the height side
        if side + step + 2 * (side + step) <= leg * sqrt(2):
            side += step
        step /= 2
    return round(side * side, 6)

