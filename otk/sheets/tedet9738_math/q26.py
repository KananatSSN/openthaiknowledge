"""ข้อ 26 — 2 of 16 small triangles.

``check`` uses the legs of the triangle; s is the side of the square."""
from fractions import Fraction

PARAMS = {'s': 32}
ANSWER = 128
VARIANTS = [{'s': 24}]


def solve(s=32):
    small = Fraction(s * s, 2 + 2 + 2 * 4 + 2 + 2)
    return 2 * small


def check(s=32):
    leg = s // 2
    return leg * leg // 2

