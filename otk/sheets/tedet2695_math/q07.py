"""ข้อ 7 — 225 · 44/12.

``check`` works per rai; a is the area."""
from fractions import Fraction

PARAMS = {'a': 90}
ANSWER = 825
VARIANTS = [{'a': 120}]


def solve(a=90):
    return Fraction(5, 2) * a * Fraction(44, 12)


def check(a=90):
    return a * 25 * 44 // 120

