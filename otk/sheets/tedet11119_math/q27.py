"""ข้อ 27 — 16 + 8 + 12.

``check`` tries the side of the smallest square; p is the length around the largest."""
from fractions import Fraction

PARAMS = {'p': 64}
ANSWER = 36
VARIANTS = [{'p': 128}]


def solve(p=64):
    side = Fraction(p, 4)
    return side + side / 2 + side * Fraction(3, 4)


def check(p=64):
    for s in range(1, 99):
        side = s + 3 * s
        if 4 * side == p:
            return side + side // 2 + 3 * s
    return None

