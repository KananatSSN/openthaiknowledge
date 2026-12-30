"""ข้อ 30 — 27, 18, 9, 6, 3.

``check`` counts small triangles; n is the number of the picture."""
from fractions import Fraction

PARAMS = {'n': 5}
ANSWER = 3
VARIANTS = [{'n': 7}]


def solve(n=5):
    area = Fraction(27)
    for k in range(1, n):
        area *= Fraction(2, 3) if k % 2 else Fraction(1, 2)
    return area


def check(n=5):
    # a triangle of 9 parts loses 3 corners; a hexagon of 6 parts halves; two folds leave a third
    return 27 / 3 ** (n // 2) if n % 2 else 27 / 3 ** (n // 2 - 1) * 6 / 9
