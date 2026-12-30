"""ข้อ 24 — 3 rulers are 4 pencils.

``check`` gives the lengths numbers; n is the 9 rulers."""
from fractions import Fraction

PARAMS = {'n': 9}
ANSWER = 12
VARIANTS = [{'n': 12}]


def solve(n=9):
    return Fraction(8, 6) * n


def check(n=9):
    pencil, ruler = 6, 8                         # 8 pencils are 6 rulers
    return next(k for k in range(100) if k * pencil == n * ruler)

