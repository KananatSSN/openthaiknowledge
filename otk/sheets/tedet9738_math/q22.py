"""ข้อ 22 — 1/2 − (12/17 − 2/5) = 33/170.

``check`` counts parts of 510; s is the 17 of 17/30."""
from fractions import Fraction
from math import gcd

PARAMS = {'s': 17}
ANSWER = 203
VARIANTS = [{'s': 16}]


def solve(s=17):
    north = Fraction(1, 2) - Fraction(12, 17) * (1 - Fraction(s, 30))
    return north.numerator + north.denominator


def check(s=17):
    land = 510 // 17 * 5
    south_land = 255 - 360 * s // 30
    north = land - south_land
    k = gcd(north, 510)
    return (north + 510) // k

