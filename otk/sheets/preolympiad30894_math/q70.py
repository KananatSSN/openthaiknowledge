"""ข้อ 70 — Similar triangles with ratio 1 : 5 have areas 1 : 25.

CD : CB = 1 : n; the answer is a/b. ``check`` works out both areas."""
from fractions import Fraction

PARAMS = {'n': 5}
ANSWER = Fraction(1, 25)
VARIANTS = [{'n': 2}, {'n': 3}, {'n': 7}]


def solve(n=5):
    return Fraction(1, n * n)


def check(n=5):
    cb, ab = 20, 13
    cd = Fraction(cb, n)
    ed = cd * ab / cb
    return (cd * ed / 2) / Fraction(cb * ab, 2)
