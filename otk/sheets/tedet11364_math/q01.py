"""ข้อ 1 — The creases are two diameters.

``check`` adds the four radii between the parts; d is the 14 cm."""
from fractions import Fraction

PARAMS = {'d': 14}
ANSWER = 28
VARIANTS = [{'d': 20}]


def solve(d=14):
    return 2 * d


def check(d=14):
    parts, creases = 1, 0
    for _ in range(2):
        parts *= 2
    for _ in range(parts):
        creases += Fraction(d, 2)
    return creases

