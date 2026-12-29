"""ข้อ 85 — BC = 16, DC = 12, and DE = DC·AB/AC = 12·12/20 = 36/5.

``check`` uses the area of triangle ADC."""
import math
from fractions import Fraction

PARAMS = {'ab': 12, 'ac': 20, 'bd': 4}
ANSWER = Fraction(36, 5)
VARIANTS = [{'bd': 6}, {'ab': 5, 'ac': 13, 'bd': 2}, {'ab': 8, 'ac': 17, 'bd': 7}]


def solve(ab=12, ac=20, bd=4):
    bc = math.isqrt(ac * ac - ab * ab)
    return Fraction((bc - bd) * ab, ac)


def check(ab=12, ac=20, bd=4):
    dc = math.sqrt(ac * ac - ab * ab) - bd
    area = dc * ab / 2
    return 2 * area / ac
