"""ข้อ 26 — 162 cm³ of air stand 4.5 cm high in the narrow part.

``check`` compares the volumes of water; a is the empty height in hundredths."""
from fractions import Fraction

PARAMS = {'a': 162}
ANSWER = 205
VARIANTS = [{'a': 180}]


def solve(a=162):
    return 250 - Fraction(a, 36) * 10


def check(a=162):
    water = 10 * 10 * 15 + 6 * 6 * 10 - Fraction(a, 100) * 100
    return 10 * (15 + (water - 1500) / 36)

