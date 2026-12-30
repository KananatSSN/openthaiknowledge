"""ข้อ 8 — The width is 12, so the radius is 10.

``check`` tries the sides and checks the right triangle; p is the perimeter 56."""
from fractions import Fraction

PARAMS = {'p': 56, 'd': 4}
ANSWER = 80
VARIANTS = [{'p': 28, 'd': 2}]


def solve(p=56, d=4):
    wide = Fraction(p, 4) - Fraction(d, 2)
    return 8 * (wide - Fraction(d, 2))


def check(p=56, d=4):
    for w in range(1, p):
        r = Fraction(2 * w - d, 2)
        if 2 * (w + w + d) == p and r > 0 and w * w + (w + d) ** 2 == (2 * r) ** 2:
            return 4 * 2 * r
    return None

