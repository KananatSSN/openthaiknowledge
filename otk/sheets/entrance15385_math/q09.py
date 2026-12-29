"""ข้อ 9 — cos B = (49 + 64 − 25)/112 = 11/14, and sin²(B/2) = (1 − cos B)/2.

``check`` puts the triangle on the plane and halves the angle."""
from fractions import Fraction as F
from math import atan2, sin, sqrt

PARAMS = {'ca': 5, 'ab': 7, 'bc': 8}
ANSWER = F(3, 28)
VARIANTS = [{'ca': 6}, {'ab': 5}]


def solve(ca=5, ab=7, bc=8):
    return (1 - F(ab ** 2 + bc ** 2 - ca ** 2, 2 * ab * bc)) / 2


def check(ca=5, ab=7, bc=8):
    # B at the origin, C at (bc, 0)
    x = (ab ** 2 - ca ** 2 + bc ** 2) / (2 * bc)
    return sin(atan2(sqrt(ab ** 2 - x * x), x) / 2) ** 2
