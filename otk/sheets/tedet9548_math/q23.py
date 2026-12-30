"""ข้อ 23 — 1,440 cm³ of water from 200 cubes.

``check`` melts the cubes; r is the rise in hundredths of a centimetre."""
from fractions import Fraction

PARAMS = {'r': 144}
ANSWER = 8
VARIANTS = [{'r': 162}]


def solve(r=144):
    return Fraction(50 * 20 * r, 100) / 200 * Fraction(10, 9)


def check(r=144):
    return next(v for v in range(1, 200) if 200 * v * 9 * 10 == 50 * 20 * r)

