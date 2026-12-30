"""ข้อ 25 — The radii are 3 and 9; the small cone (√135 high) rests where the large one is 3 wide, √63 · 2/3 = √28 up.

``check`` computes the heights; s is the 12."""
from fractions import Fraction
from math import sqrt

PARAMS = {'s': 12}
ANSWER = 163
VARIANTS = [{'s': 24}]


def solve(s=12):
    u = Fraction(s, 4)
    return s * s - u * u + (s * s - 9 * u * u) * Fraction(4, 9)


def check(s=12):
    r1, r2 = s * 90 / 360, s * 270 / 360
    h1, h2 = sqrt(s * s - r1 * r1), sqrt(s * s - r2 * r2)
    # go down the large cone from its tip until it is r1 wide
    low = h2 - h2 * r1 / r2
    return round(h1 ** 2 + low ** 2, 6)

