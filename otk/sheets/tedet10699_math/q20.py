"""ข้อ 20 — The radii are 9 and 7: (81 − 49)/2.

``check`` places the points on a line; d is the 24 cm."""
from fractions import Fraction

PARAMS = {'d': 24}
ANSWER = 16
VARIANTS = [{'d': 48}]


def solve(d=24):
    ac, bc = Fraction(3, 4) * d, Fraction(3, 4) * d - Fraction(d, 6)
    return (ac * ac - bc * bc) / 8


def check(d=24):
    A, D = Fraction(0), Fraction(d)
    mid = (A + D) / 2
    B, C = (2 * A + mid) / 3, (mid + D) / 2
    # the two half circles touch at C, so use the radii
    R, r = (C - A) / 2, (C - B) / 2
    return (R - r) * (R + r) / 2

