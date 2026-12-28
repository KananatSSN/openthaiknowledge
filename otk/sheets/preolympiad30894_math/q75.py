"""ข้อ 75 — The triangles are similar with ratio 6 : 2, so the areas are in the ratio 9.

``check`` splits the distance 10 into the two heights."""
from fractions import Fraction

PARAMS = {'ab': 2, 'dc': 6, 'h': 10}
ANSWER = 9
VARIANTS = [{'dc': 8}, {'ab': 3, 'dc': 4}, {'ab': 5, 'dc': 2, 'h': 7}]


def solve(ab=2, dc=6, h=10):
    return Fraction(dc, ab) ** 2


def check(ab=2, dc=6, h=10):
    top = Fraction(h * ab, ab + dc)
    return (dc * (h - top) / 2) / (ab * top / 2)
