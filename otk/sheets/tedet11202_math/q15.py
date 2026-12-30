"""ข้อ 15 — 19, 20 and 21.

``check`` multiplies crosswise; n is the numerator."""
from fractions import Fraction

PARAMS = {'n': 8}
ANSWER = 60
VARIANTS = [{'n': 7}]


def solve(n=8):
    return sum(a for a in range(1, 200) if Fraction(3, 8) < Fraction(n, a) < Fraction(4, 9))


def check(n=8):
    return sum(a for a in range(1, 200) if 3 * a < 8 * n and 9 * n < 4 * a)

