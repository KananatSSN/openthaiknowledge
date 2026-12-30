"""ข้อ 16 — With the side s: MC = s/7, the upper part is 4s/7 high, TM = 2s/7 = 1 and IT = s/2, so s = 7/2 and IT − MC = 7/4 − 1/2 = 5/4.

``check`` builds the areas; tm is the side TM."""
from fractions import Fraction

PARAMS = {'tm': 1}
ANSWER = Fraction(5, 4)
VARIANTS = [{'tm': 2}]


def solve(tm=1):
    s = Fraction(7 * tm, 2)
    return s / 2 - s / 7


def check(tm=1):
    for n in range(1, 400):
        s = Fraction(n, 4)
        piece = s * s / 7
        mc = piece / s
        it = piece / tm
        tall = piece / (2 * tm)                             # width of an upright piece, 2 · TM high
        if 3 * mc + 2 * tm == s and 2 * tall + it == s:
            return it - mc

