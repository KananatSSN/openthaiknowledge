"""ข้อ 14 — 1/6 and 1/3 make half of the work in 3 days.

``check`` counts the work in small parts; j is Jane's 6."""
from fractions import Fraction

PARAMS = {'j': 6}
ANSWER = 6
VARIANTS = [{'j': 3}]


def solve(j=6):
    return 3 / (Fraction(1, j) + Fraction(1, 3))


def check(j=6):
    # 3j parts: Jane does 3 and June j of them in 3 days
    return 3 * (3 * j) / (3 + j)

