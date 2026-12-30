"""ข้อ 28 — 88,480,000 lies between 2²⁶ and 2²⁷.

``check`` doubles the sheets; h is the 8848 m."""
from fractions import Fraction

PARAMS = {'h': 8848}
ANSWER = 27
VARIANTS = [{'h': 3000}]


def solve(h=8848):
    return (h * 10000).bit_length()


def check(h=8848):
    thick, cuts = Fraction(1, 10), 0             # millimetres
    while thick <= h * 1000:
        thick, cuts = 2 * thick, cuts + 1
    return cuts

