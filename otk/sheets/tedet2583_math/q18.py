"""ข้อ 18 — (150 + 138)/2 = 144 and 138/2 = 69.

``check`` follows the rays to the mirror image; h is the 150."""
from fractions import Fraction

PARAMS = {'h': 150}
ANSWER = 213
VARIANTS = [{'h': 160}]


def solve(h=150):
    return Fraction(h + h - 12, 2) + Fraction(h - 12, 2)


def check(h=150):
    eye, d = h - 12, 90                       # d cm away from the mirror, the image 2d away
    top = eye + (h - eye) * d / (2 * d)
    low = eye + (0 - eye) * d / (2 * d)
    return top + low

